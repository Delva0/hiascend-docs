#!/usr/bin/env python3
"""Read-only upstream version-drift probe for `hiascend.com` public `llms.txt` indexes.

Inspects the `version_watch` entries in `sources.yaml` using plain HTTP GET against
`robots.txt`-allowed `llms.txt` endpoints (no login, no WAF bypass, no scraping).
When Huawei publishes a new HDK / CANN / MindCluster release token (e.g., HDK `2610` -> `2620`
or CANN `920` -> `930`), emits a Markdown checklist report and sets `GITHUB_OUTPUT` variables
so weekly GitHub Actions can open a single deduplicated reminder Issue for the manually imported
`.xlsx` / PDF attachments. Fails closed on WAF / HTML / empty responses so transient blocks
never file false-positive `*:none` Issues.
"""
from __future__ import annotations

import argparse
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCES = REPO_ROOT / "sources.yaml"
USER_AGENT = "Mozilla/5.0 (compatible; hiascend-docs-sync/1.0; +https://www.hiascend.com/robots.txt)"
VERSION_TOKEN_RE = re.compile(r"/document/detail/zh/[^/\s\]]+/([^/\s\]]+)")
WAF_OR_HTML_RE = re.compile(
    r"(?:<!doctype\s+html|<html\b|HuaweiCloudWAF|Please\s+Enable\s+JavaScript|Access\s+Denied|<title>)",
    re.IGNORECASE,
)


def is_waf_or_html(text: str) -> bool:
    """Return True if an upstream response looks like an HTML error / WAF challenge page."""
    head = text.lstrip()[:4000]
    return bool(WAF_OR_HTML_RE.search(head))


def extract_version_tokens(index_text: str) -> list[str]:
    """Extract sorted unique Huawei release tokens from `/document/detail/zh/<product>/<ver>/` links."""
    if not index_text or is_waf_or_html(index_text):
        return []
    return sorted(set(VERSION_TOKEN_RE.findall(index_text)))


def fetch_index_text(url: str, timeout_s: int = 25, retries: int = 3) -> str:
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout_s) as resp:  # noqa: S310
                text = resp.read().decode("utf-8", errors="replace")
            if is_waf_or_html(text):
                raise RuntimeError(f"WAF or HTML response returned from {url}")
            return text
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 404, 410):
                raise
            last_err = exc
        except Exception as exc:
            last_err = exc
        time.sleep(0.8 * (attempt + 1))
    assert last_err is not None
    raise last_err


def evaluate_drift(
    watch_entries: list[dict[str, Any]],
    fetched_texts: dict[str, str],
) -> tuple[list[dict[str, Any]], list[str]]:
    """Compare observed version tokens against `expected_tokens` for each watched product.

    Returns `(drifts, probe_errors)`. Empty or WAF/HTML responses are reported in `probe_errors`
    and NEVER treated as version drift so transient blocks cannot open false-positive Issues.
    """
    drifts: list[dict[str, Any]] = []
    probe_errors: list[str] = []
    for entry in watch_entries:
        product = str(entry["product"])
        url = str(entry["index_url"])
        expected = sorted(str(t) for t in (entry.get("expected_tokens") or []))
        raw = fetched_texts.get(url, "")
        if not raw.strip():
            probe_errors.append(f"{product}: empty response from {url}")
            continue
        if is_waf_or_html(raw):
            probe_errors.append(f"{product}: HTML/WAF challenge response from {url}")
            continue
        observed = extract_version_tokens(raw)
        if not observed:
            probe_errors.append(f"{product}: 0 release tokens parsed from {url}")
            continue
        if observed != expected:
            drifts.append({
                "product": product,
                "index_url": url,
                "expected": expected,
                "observed": observed,
                "manual_artifacts": list(entry.get("manual_artifacts") or []),
            })
    return drifts, probe_errors


def render_drift_report(drifts: list[dict[str, Any]]) -> tuple[str, str]:
    """Return `(issue_title, issue_body_markdown)` for a non-empty drift list."""
    sig_parts = [
        f"{d['product']}:{'+'.join(d['observed'])}"
        for d in drifts
    ]
    signature = ", ".join(sig_parts)
    title = f"[Upstream Update] New Huawei Ascend doc version detected ({signature})"

    lines = [
        "Weekly read-only `llms.txt` version-watch detected upstream release token changes on `hiascend.com`.",
        "",
        "| Product | Baseline (`sources.yaml`) | Observed (`llms.txt`) | Index URL |",
        "|---|---|---|---|",
    ]
    for d in drifts:
        exp_s = ", ".join(f"`{t}`" for t in d["expected"]) or "_none_"
        obs_s = ", ".join(f"`{t}`" for t in d["observed"]) or "_none_"
        lines.append(f"| **{d['product']}** | {exp_s} | {obs_s} | {d['index_url']} |")

    lines.extend(["", "## Manual Import Checklist (`.cache/local-imports/`)", ""])
    for d in drifts:
        lines.append(f"### {d['product']} (`{', '.join(d['expected'])}` -> `{', '.join(d['observed'])}`)")
        for item in d["manual_artifacts"]:
            lines.append(f"- [ ] {item}")
        lines.append("")

    lines.extend([
        "## After Importing",
        "",
        "1. Place newly downloaded `.xlsx` / `.pdf` manuals into `.cache/local-imports/` (gitignored).",
        "2. Update `sources.yaml` (version labels & `version_watch[*].expected_tokens`).",
        "3. Run `python3 scripts/sync_docs.py` and `python3 tests/test_sync_docs.py`, then commit & push.",
        "",
        f"<!-- version-drift-signature: {signature} -->",
        "",
    ])
    return title, "\n".join(lines)


def _write_github_output(path_str: str, kv: dict[str, str]) -> None:
    if not path_str:
        return
    with Path(path_str).open("a", encoding="utf-8", newline="\n") as fh:
        for k, v in kv.items():
            clean_v = v.replace("\r", " ").replace("\n", " ")
            fh.write(f"{k}={clean_v}\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sources", type=Path, default=DEFAULT_SOURCES)
    ap.add_argument("--report-file", type=Path, help="Optional path to write Markdown drift report")
    ap.add_argument("--github-output", default=os.environ.get("GITHUB_OUTPUT", ""))
    ap.add_argument("--check-exit-code", action="store_true", help="Exit 2 when drift is detected")
    args = ap.parse_args()

    cfg = yaml.safe_load(args.sources.read_text(encoding="utf-8"))
    watch_entries = cfg.get("version_watch") or []
    if not watch_entries:
        print("No `version_watch` entries configured in sources.yaml.")
        _write_github_output(args.github_output, {"drift_detected": "false"})
        return 0

    fetched: dict[str, str] = {}
    fetch_errors: list[str] = []
    for entry in watch_entries:
        url = str(entry["index_url"])
        if url in fetched:
            continue
        try:
            fetched[url] = fetch_index_text(url)
        except Exception as exc:
            fetch_errors.append(f"{entry['product']}: fetch failed for {url}: {exc}")
            fetched[url] = ""

    drifts, parse_errors = evaluate_drift(watch_entries, fetched)
    all_errors = fetch_errors + [e for e in parse_errors if not any(e.startswith(fe.split(":", 1)[0] + ":") for fe in fetch_errors)]
    if all_errors:
        for err in all_errors:
            print(f"[WARN] {err}")

    if not drifts:
        if all_errors:
            print("Upstream version watch skipped notification due to transient probe error(s).")
            _write_github_output(args.github_output, {"drift_detected": "false"})
            return 0
        summary = ", ".join(
            f"{e['product']}={e.get('expected_tokens', [])}" for e in watch_entries
        )
        print(f"Upstream version watch clean (no drift): {summary}")
        _write_github_output(args.github_output, {"drift_detected": "false"})
        return 0

    title, body = render_drift_report(drifts)
    print(title)
    print(body)
    if args.report_file:
        args.report_file.parent.mkdir(parents=True, exist_ok=True)
        args.report_file.write_text(body, encoding="utf-8", newline="\n")
    _write_github_output(
        args.github_output,
        {
            "drift_detected": "true",
            "issue_title": title,
        },
    )
    return 2 if args.check_exit_code else 0


if __name__ == "__main__":
    raise SystemExit(main())

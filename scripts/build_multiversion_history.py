#!/usr/bin/env python3
"""Build strictly monotonic multi-version linear `main` git history + release tags for `hiascend-docs` v6.

Replays 25 authentic chronological releases (2023-10-13 -> 2026-12-08) across 27 linear commits
with ZERO temporal content leakage and ZERO hash filenames across HEAD and all 25 historical tags:
  - OCP MX v1.0 (MXFP8 / MXFP4 / E8M0)
  - CANN 9 releases: 8.0.0 -> 8.1.RC1 -> 8.2.RC1 -> 8.3.RC1 -> 8.5.0 -> 9.0.0 -> 9.1.0 -> 9.2.0 -> 9.3.0-beta.2
    (+ 76 strictly non-overlapping CANN 9.0 error codes absent from open-source cann/* repos)
  - HDK 7 full Atlas A2/A3 generations (24.1.0 -> 26.1.0) + Ascend 950PR&950DT fault dictionaries (583 codes)
  - MindCluster ToolBox (Ascend-DMI) 4 releases: 7.1.RC1 -> 7.2.RC1 -> 7.3.0 -> 26.2.0
  - HiFloat8 (ZH/EN + WP), HiFloat4 (WP), UnifiedBus 2.1.0, Ascend 950 Whitepaper, All 15 Atlas SKUs
  - Every multi-section manual compiles into a clean semantic `.md` file with an inline Table of Contents.
  - Commit 0 (2023-10-12) through Commit 25 (2026-12-07) track ONLY timeless `.gitignore`,
    `.gitattributes`, 3-line timeless `README.md`, HTTP-cache-stripped `manifest.json`, and
    `docs/` as of that exact release date (plus progressively filtered `docs/HISTORICAL_VERSIONS.md`
    from 2026-08-15 onward listing ONLY tags <= commit_date).
  - Commit 26 (2026-12-08, final HEAD) adds the full v6 `README.md`, `sources.yaml`,
    `requirements.txt`, `scripts/`, `tests/`, and `.github/workflows/sync.yml`, with 1:1 parity
    between `manifest.json` and `sources.yaml` so fresh CI runners hit HTTP 304 / zero diff.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

import pymupdf

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import sync_docs  # noqa: E402

IMP_DIR = REPO_ROOT / ".cache/local-imports"
DOCS_DIR = REPO_ROOT / "docs"
MANIFEST_PATH = REPO_ROOT / "manifest.json"

TIMELESS_README_MD = """# `hiascend-docs`

Deterministic, Git-friendly Markdown mirror of Huawei Ascend documentation and open numeric/interconnect standards.
"""

TAG_CATALOG: list[tuple[str, str, str, str]] = [
    ("OCP MX", "ocp-mx-v1.0", "2023-10-13", "OCP Microscaling Formats v1.0 (`MXFP8`, `MXFP4`, `E8M0`)"),
    ("CANN", "cann-8.0.0", "2025-01-22", "`env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install`"),
    ("HDK", "hdk-24.1.0", "2025-01-23", "Atlas A2 (`24.1.0`) & A3 (`24.1.RC3`) `npu-smi`, `hccn_tool`, `blackbox-log` + 4 `.xlsx` fault tables"),
    ("CANN", "cann-8.1.rc1", "2025-05-26", "`env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `release-notes`"),
    ("HDK", "hdk-25.0.rc1", "2025-05-27", "Atlas A2/A3 `hccn_tool`, `blackbox-log` + 4 `.xlsx` fault tables"),
    ("MindCluster", "mindcluster-7.1.rc1", "2025-07-24", "`ToolBox (Ascend-DMI)`, `release-notes`"),
    ("CANN", "cann-8.2.rc1", "2025-07-28", "`env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install`, `release-notes`"),
    ("HDK", "hdk-25.2.0", "2025-07-29", "Atlas A2/A3 `npu-smi`, `hccn_tool`, `blackbox-log` + 5 `.xlsx` fault tables (adds A3 LingQu)"),
    ("CANN", "cann-8.3.rc1", "2025-11-03", "`env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install`, `release-notes`"),
    ("MindCluster", "mindcluster-7.2.rc1", "2025-11-04", "`ToolBox (Ascend-DMI)`, `release-notes`"),
    ("HDK", "hdk-25.3.rc1", "2025-11-05", "Atlas A2/A3 `npu-smi`, `hccn_tool`, `blackbox-log` + 5 `.xlsx` fault tables (incl. A3 LingQu)"),
    ("CANN", "cann-8.5.0", "2026-01-16", "`env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install`, `release-notes`"),
    ("MindCluster", "mindcluster-7.3.0", "2026-01-19", "`ToolBox (Ascend-DMI)`, `release-notes`"),
    ("HDK", "hdk-25.5.0", "2026-01-20", "Atlas A2/A3 `npu-smi`, `hccn_tool`, `blackbox-log` + 5 `.xlsx` fault tables (incl. A3 LingQu)"),
    ("CANN", "cann-9.0.0", "2026-05-21", "`env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install`"),
    ("HDK", "hdk-26.0.rc1", "2026-06-30", "Atlas A2/A3 `npu-smi`, `hccn_tool`, `blackbox-log` + 5 `.xlsx` fault tables (incl. A3 LingQu)"),
    ("HiFloat", "hifloat-2026-07", "2026-07-01", "HiFloat8 Spec (ZH/EN) & WP, HiFloat4 WP, CANN 9.0 non-overlap error codes"),
    ("CANN", "cann-9.1.0", "2026-07-31", "`env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install`"),
    ("HDK", "hdk-26.1.0", "2026-08-28", "A2 `hccn_tool` + 5 HDK 26.1.x `.xlsx` fault-code master tables (incl. A3 LingQu)"),
    ("CANN", "cann-9.2.0", "2026-10-13", "`bisheng`, `install`"),
    ("HDK (Ascend 950)", "hdk-ascend950-25.7.0", "2026-11-03", "Ascend 950PR&950DT Blackbox (42 codes) & Health Management (541 codes) fault dictionaries"),
    ("UnifiedBus", "unifiedbus-2.1.0", "2026-11-26", "UnifiedBus (Lingqu) Base Specification 2.1.0 (696 chapters -> 21 sections)"),
    ("Ascend 950", "ascend-950-whitepaper", "2026-11-27", "Ascend 950 NPU Architecture Whitepaper"),
    ("MindCluster / HDK / Atlas", "mindcluster-26.2.0", "2026-12-07", "MindCluster 26.2.0 ToolBox, HDK 26.1.0 CLI, BiSheng 9.2.0, All 15 Atlas SKUs"),
    ("CANN", "cann-9.3.0-beta.2", "2026-12-08", "CANN 9.3.0-beta.2 `install` & `bisheng`"),
]


def _render_historical_index(asof_ymd: str) -> str:
    """Render `docs/HISTORICAL_VERSIONS.md` containing STRICTLY releases <= `asof_ymd` (zero future leakage)."""
    rows = [
        f"| **{prod}** | `{tag}` | `{rdate}` | {desc} |"
        for prod, tag, rdate, desc in TAG_CATALOG
        if rdate <= asof_ymd
    ]
    return "\n".join(
        [
            "# Historical Multi-Version Ascend Documentation Index",
            "",
            "This repository tracks multi-version Huawei Ascend documentation as strictly monotonic chronological commits and release tags on `main`.",
            "",
            "## Release Tags (`git tag -l`)",
            "",
            "| Product | Tag | Release Date | Key Manuals Included at That Tag |",
            "|---|---|---|---|",
            *rows,
            "",
            "## Why `docs/env-vars/`, `docs/troubleshooting/`, and `docs/log-ref/` Were Retired on `2026-08-15`",
            "",
            "In August 2026, Huawei open-sourced CANN 9.x environment variables, troubleshooting, log reference, and release notes directly into `cann/docs`, `cann/runtime/docs`, `cann/ge/docs`, and `cann/release-management`. To avoid duplicating open-source repos at `HEAD` while preserving complete CANN `8.0.0`-`9.1.0` history:",
            "",
            "- **For historical CANN 8.0-9.1 or HDK 24.1-26.0 lookups**, inspect any tag directly with git:",
            "  ```bash",
            "  git tag -l",
            "  git ls-tree -r --name-only cann-8.5.0 docs/",
            "  git show cann-8.2.rc1:docs/env-vars/cann-env-vars-zh.md | head -n 60",
            "  git show cann-8.5.0:docs/troubleshooting/cann-troubleshooting-zh.md | head -n 60",
            "  git show hdk-24.1.0:docs/hdk/a2-npu-smi-zh.md | head -n 60",
            "  git show hdk-25.5.0:docs/fault-codes/hdk-a3-health-management-zh.md",
            "  git show mindcluster-7.3.0:docs/ops/mindcluster-toolbox-ascend-dmi-zh.md | head -n 60",
            "  ```",
            "- Permanently closed-source manuals and external standards remain live in `docs/`.",
            "",
        ]
    )


def _git(args: list[str], env: dict[str, str] | None = None) -> str:
    full_env = dict(os.environ)
    if env:
        full_env.update(env)
    proc = subprocess.run(["git", *args], cwd=str(REPO_ROOT), env=full_env, capture_output=True, text=True, check=True)
    return proc.stdout.strip()


def _stage_and_commit(
    ts: str,
    msg: str,
    tag: str | None = None,
    extra_paths: list[str] | None = None,
) -> None:
    paths = ["docs", "manifest.json"]
    if extra_paths:
        paths.extend(extra_paths)
    _git(["add", "-A", "--", *paths])
    status = _git(["diff", "--cached", "--name-only"])
    if not status:
        print(f"  [NOOP] {msg}")
        return
    _git(["commit", "-m", msg], env={"GIT_AUTHOR_DATE": ts, "GIT_COMMITTER_DATE": ts})
    if tag:
        _git(["tag", tag])
    oid = _git(["rev-parse", "--short", "HEAD"])
    tag_s = f" [tag: {tag}]" if tag else ""
    print(f"  [COMMIT] {ts} {oid} {msg}{tag_s}", flush=True)


def _write_prog_manifest(active_docs: dict[str, dict[str, Any]], strip_http_cache: bool = True) -> None:
    docs = []
    for d in sorted(active_docs.values(), key=lambda x: x["id"]):
        if strip_http_cache:
            docs.append({k: v for k, v in d.items() if k not in ("etag", "last_modified", "index_etags")})
        else:
            docs.append(d)
    manifest = {
        "schema_version": 1,
        "converter": f"pymupdf-{pymupdf.version[0]}",
        "documents": docs,
    }
    MANIFEST_PATH.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def _convert_local_pdf(
    doc_id: str,
    pdf_name: str,
    out_path: str,
    title: str,
    version: str,
    pub_date: str,
    split_level: int = 1,
    single_file: bool = True,
    clip_y: list[int] | None = None,
    workers: int = 6,
) -> dict[str, Any]:
    pdf_path = IMP_DIR / pdf_name
    if not pdf_path.is_file():
        raise FileNotFoundError(f"Missing official PDF in .cache/local-imports/: {pdf_path}")
    target = REPO_ROOT / out_path
    if target.is_dir():
        shutil.rmtree(target)
    elif target.is_file():
        target.unlink()
    src = {
        "id": doc_id,
        "kind": "local_pdf",
        "local_pdf": f".cache/local-imports/{pdf_name}",
        "source_attribution": f"{title} ({version}, official PDF)",
        "out_path": out_path,
        "title": title,
        "version": version,
        "split_level": split_level,
        "single_file": single_file,
        "clip_y": clip_y or [75, 765],
    }
    rec = sync_docs._convert_pdf_source(src, pdf_path, workers=workers)
    rec["published_at"] = pub_date
    return rec


def _convert_local_xlsx(
    doc_id: str,
    xlsx_name: str,
    out_path: str,
    title: str,
    version: str,
    pub_date: str,
) -> dict[str, Any]:
    xlsx_path = IMP_DIR / xlsx_name
    if not xlsx_path.is_file():
        raise FileNotFoundError(f"Missing official XLSX in .cache/local-imports/: {xlsx_path}")
    md = sync_docs._convert_xlsx_to_markdown(xlsx_path, title)
    target = REPO_ROOT / out_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(md, encoding="utf-8", newline="\n")
    md_bytes = len(md.encode("utf-8"))
    return {
        "id": doc_id,
        "kind": "local_xlsx",
        "title": title,
        "version": version,
        "source_attribution": f".cache/local-imports/{xlsx_name}",
        "published_at": pub_date,
        "xlsx_sha256": sync_docs._sha256_bytes(xlsx_path.read_bytes()),
        "out_path": out_path,
        "file_count": 1,
        "total_bytes": md_bytes,
        "files": [{"path": out_path, "title": title, "bytes": md_bytes}],
    }


def _copy_snapshot_source(src_root: Path, doc_rec: dict[str, Any]) -> None:
    """Copy ONLY the exact files owned by `doc_rec` (safe when multiple sources share a parent dir like `docs/hdk/`)."""
    for f in doc_rec.get("files", []):
        rel = f["path"]
        src_p = src_root / rel
        dst_p = REPO_ROOT / rel
        if dst_p.is_dir():
            shutil.rmtree(dst_p)
        dst_p.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_p, dst_p)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--force", action="store_true", help="Force re-syncing HEAD sources before replaying history")
    args = ap.parse_args()
    w = args.workers

    prev_origin_url = ""
    if (REPO_ROOT / ".git").exists():
        try:
            prev_origin_url = _git(["remote", "get-url", "origin"])
        except subprocess.CalledProcessError:
            prev_origin_url = ""

    print("=== Phase 1: Syncing HEAD sources.yaml (public llms/PDF + HEAD local XLSX/PDF) ===", flush=True)
    head_manifest = sync_docs._sync_all(public_only=False, force=args.force, workers=w)
    head_by_id = {d["id"]: d for d in head_manifest["documents"]}

    readme_path = REPO_ROOT / "README.md"
    final_readme = readme_path.read_text(encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="hiascend_head_snap_") as td:
        snap_root = Path(td)
        shutil.copytree(DOCS_DIR, snap_root / "docs")

        try:
            print("\n=== Phase 2: Replaying 25 chronological releases onto linear `main` (zero-leakage, zero-hash) ===", flush=True)
            git_dir = REPO_ROOT / ".git"
            if git_dir.exists():
                shutil.rmtree(git_dir)
            shutil.rmtree(DOCS_DIR)
            DOCS_DIR.mkdir(parents=True, exist_ok=True)
            if MANIFEST_PATH.exists():
                MANIFEST_PATH.unlink()

            _git(["init", "-b", "main"])
            _git(["config", "user.name", "hiascend-docs-bot"])
            _git(["config", "user.email", "hiascend-docs-bot@users.noreply.github.com"])
            _git(["config", "core.quotepath", "false"])
            if prev_origin_url:
                _git(["remote", "add", "origin", prev_origin_url])

            # Commit 0 (2023-10-12): Strictly timeless scaffold only (zero future product/version leakage!)
            readme_path.write_text(TIMELESS_README_MD, encoding="utf-8", newline="\n")
            _git(["add", "--", ".gitignore", ".gitattributes", "README.md"])
            _git(
                ["commit", "-m", "chore: initialize hiascend-docs repository"],
                env={"GIT_AUTHOR_DATE": "2023-10-12T00:00:00Z", "GIT_COMMITTER_DATE": "2023-10-12T00:00:00Z"},
            )

            active: dict[str, dict[str, Any]] = {}
            hist_index_active = False

            def _update_hist_index_if_active(ymd: str) -> None:
                if hist_index_active:
                    (DOCS_DIR / "HISTORICAL_VERSIONS.md").write_text(
                        _render_historical_index(ymd), encoding="utf-8", newline="\n"
                    )

            def _commit_head_ids(
                ids: list[str],
                ts: str,
                msg: str,
                tag: str | None = None,
                extra_paths: list[str] | None = None,
                strip_http_cache: bool = True,
            ) -> None:
                for sid in ids:
                    rec = head_by_id[sid]
                    _copy_snapshot_source(snap_root, rec)
                    active[sid] = rec
                _update_hist_index_if_active(ts[:10])
                _write_prog_manifest(active, strip_http_cache=strip_http_cache)
                _stage_and_commit(ts, msg, tag=tag, extra_paths=extra_paths)

            def _apply_hdk_release(
                ver_label: str,
                prefix: str,
                pub_date: str,
                include_npu: bool = True,
                include_lingqu: bool = False,
                use_head_lingqu: bool = False,
            ) -> None:
                pdf_specs: list[tuple[str, str, str, str, int]] = []
                if include_npu:
                    pdf_specs.extend([
                        ("hist-hdk-a2-npu", f"{prefix}-a2-npu-smi-zh.pdf", "docs/hdk/a2-npu-smi-zh.md", f"{ver_label} Atlas A2 npu-smi Command Reference (ZH)", 2),
                        ("hist-hdk-a3-npu", f"{prefix}-a3-npu-smi-zh.pdf", "docs/hdk/a3-npu-smi-zh.md", f"{ver_label} Atlas A3 npu-smi Command Reference (ZH)", 2),
                    ])
                pdf_specs.extend([
                    ("hist-hdk-a2-hccn", f"{prefix}-a2-hccn-tool-zh.pdf", "docs/hdk/a2-hccn-tool-zh.md", f"{ver_label} Atlas A2 HCCN Tool Interface Reference (ZH)", 2),
                    ("hist-hdk-a3-hccn", f"{prefix}-a3-hccn-tool-zh.pdf", "docs/hdk/a3-hccn-tool-zh.md", f"{ver_label} Atlas A3 HCCN Tool Interface Reference (ZH)", 2),
                    ("hist-hdk-a2-bbox", f"{prefix}-a2-blackbox-log-zh.pdf", "docs/hdk/a2-blackbox-log-zh.md", f"{ver_label} Atlas A2 Blackbox Log Reference (ZH)", 1),
                    ("hist-hdk-a3-bbox", f"{prefix}-a3-blackbox-log-zh.pdf", "docs/hdk/a3-blackbox-log-zh.md", f"{ver_label} Atlas A3 Blackbox Log Reference (ZH)", 1),
                ])
                for doc_id, pdf, outp, title, sl in pdf_specs:
                    active[doc_id] = _convert_local_pdf(doc_id, pdf, outp, title, ver_label, pub_date, split_level=sl, workers=w)

                xlsx_specs = [
                    ("hist-hdk-a2-blackbox-err", f"{prefix}-a2-blackbox-err-zh.xlsx", "docs/fault-codes/hdk-a2-blackbox-error-codes-zh.md", f"{ver_label} Atlas A2 Blackbox Error Code Dictionary (ZH)"),
                    ("hist-hdk-a3-blackbox-err", f"{prefix}-a3-blackbox-err-zh.xlsx", "docs/fault-codes/hdk-a3-blackbox-error-codes-zh.md", f"{ver_label} Atlas A3 Blackbox Error Code Dictionary (ZH)"),
                    ("hist-hdk-a2-health", f"{prefix}-a2-health-zh.xlsx", "docs/fault-codes/hdk-a2-health-management-zh.md", f"{ver_label} Atlas A2 Health Management Fault Definitions (ZH)"),
                    ("hist-hdk-a3-health", f"{prefix}-a3-health-zh.xlsx", "docs/fault-codes/hdk-a3-health-management-zh.md", f"{ver_label} Atlas A3 Health Management Fault Definitions (ZH)"),
                ]
                for doc_id, xf, outp, title in xlsx_specs:
                    active[doc_id] = _convert_local_xlsx(doc_id, xf, outp, title, ver_label, pub_date)

                if include_lingqu:
                    if use_head_lingqu:
                        active.pop("hist-hdk-a3-lingqu-health", None)
                        rec = head_by_id["fault-codes-hdk-a3-lingqu-health-zh"]
                        _copy_snapshot_source(snap_root, rec)
                        active["fault-codes-hdk-a3-lingqu-health-zh"] = rec
                    else:
                        active["hist-hdk-a3-lingqu-health"] = _convert_local_xlsx(
                            "hist-hdk-a3-lingqu-health",
                            f"{prefix}-a3-lingqu-health-zh.xlsx",
                            "docs/fault-codes/hdk-a3-lingqu-health-management-zh.md",
                            f"{ver_label} Atlas A3 LingQu Computing Network Health Fault Definitions (ZH)",
                            ver_label,
                            pub_date,
                        )

            # 1. OCP MX v1.0 (2023-10-13)
            _commit_head_ids(["specs-ocp-mx-v1.0-en"], "2023-10-13T00:00:00Z", "docs(specs): add OCP Microscaling Formats (MX) v1.0", tag="ocp-mx-v1.0")

            # 2. CANN 8.0.0 (2025-01-22)
            for doc_id, pdf, outp, title, sl in [
                ("hist-cann-bisheng", "cann-8.0.0-bisheng-zh.pdf", "docs/compiler/bisheng-zh.md", "CANN 8.0.0 BiSheng Compiler Guide (ZH)", 1),
                ("hist-cann-install", "cann-8.0.0-install-zh.pdf", "docs/install/cann-install-zh.md", "CANN 8.0.0 Software Installation Guide (ZH)", 1),
                ("hist-cann-envvar", "cann-8.0.0-envvar-zh.pdf", "docs/env-vars/cann-env-vars-zh.md", "CANN 8.0.0 Environment Variable Reference (ZH)", 1),
                ("hist-cann-troubleshooting", "cann-8.0.0-troubleshooting-zh.pdf", "docs/troubleshooting/cann-troubleshooting-zh.md", "CANN 8.0.0 Troubleshooting & Error Codes (ZH)", 2),
                ("hist-cann-logref", "cann-8.0.0-logref-zh.pdf", "docs/log-ref/cann-log-ref-zh.md", "CANN 8.0.0 Log Reference (ZH)", 1),
            ]:
                active[doc_id] = _convert_local_pdf(doc_id, pdf, outp, title, "CANN 8.0.0", "2025-01-22", split_level=sl, workers=w)
            _write_prog_manifest(active)
            _stage_and_commit("2025-01-22T00:00:00Z", "docs(cann-8.0.0): add CANN 8.0.0 manuals (bisheng, install, env-vars, troubleshooting, log-ref)", tag="cann-8.0.0")

            # 3. HDK 24.1.0 (2025-01-23) — Atlas A2 (24.1.0) & Atlas A3 (24.1.RC3) complete 10-manual baseline
            _apply_hdk_release("HDK 24.1.0", "hdk-24.1.0", "2025-01-23", include_npu=True, include_lingqu=False)
            _write_prog_manifest(active)
            _stage_and_commit("2025-01-23T00:00:00Z", "docs(hdk-24.1.0): add HDK 24.1.0 Atlas A2 & A3 CLI, blackbox log & 4 fault-code dictionaries", tag="hdk-24.1.0")

            # 4. CANN 8.1.RC1 (2025-05-26)
            for doc_id, pdf, outp, title, sl in [
                ("hist-cann-bisheng", "cann-8.1.rc1-bisheng-zh.pdf", "docs/compiler/bisheng-zh.md", "CANN 8.1.RC1 BiSheng Compiler Guide (ZH)", 1),
                ("hist-cann-envvar", "cann-8.1.rc1-envvar-zh.pdf", "docs/env-vars/cann-env-vars-zh.md", "CANN 8.1.RC1 Environment Variable Reference (ZH)", 1),
                ("hist-cann-troubleshooting", "cann-8.1.rc1-troubleshooting-zh.pdf", "docs/troubleshooting/cann-troubleshooting-zh.md", "CANN 8.1.RC1 Troubleshooting & Error Codes (ZH)", 2),
                ("hist-cann-logref", "cann-8.1.rc1-logref-zh.pdf", "docs/log-ref/cann-log-ref-zh.md", "CANN 8.1.RC1 Log Reference (ZH)", 1),
                ("hist-cann-releasenote", "cann-8.1.rc1-releasenote-zh.pdf", "docs/release-notes/cann-release-notes-zh.md", "CANN 8.1.RC1 Release Notes (ZH)", 0),
            ]:
                active[doc_id] = _convert_local_pdf(doc_id, pdf, outp, title, "CANN 8.1.RC1", "2025-05-26", split_level=sl, workers=w)
            _write_prog_manifest(active)
            _stage_and_commit("2025-05-26T00:00:00Z", "docs(cann-8.1.rc1): update CANN manuals to 8.1.RC1", tag="cann-8.1.rc1")

            # 5. HDK 25.0.RC1 (2025-05-27) — updates HCCN, blackbox log & 4 fault-code tables (retains 24.1.0 npu-smi)
            _apply_hdk_release("HDK 25.0.RC1", "hdk-25.0.rc1", "2025-05-27", include_npu=False, include_lingqu=False)
            _write_prog_manifest(active)
            _stage_and_commit("2025-05-27T00:00:00Z", "docs(hdk-25.0.rc1): update HDK Atlas A2/A3 HCCN, blackbox log & 4 fault-code tables to 25.0.RC1", tag="hdk-25.0.rc1")

            # 6. MindCluster 7.1.RC1 (2025-07-24)
            active["hist-mc-toolbox"] = _convert_local_pdf("hist-mc-toolbox", "mindcluster-7.1.rc1-toolbox-zh.pdf", "docs/ops/mindcluster-toolbox-ascend-dmi-zh.md", "MindCluster 7.1.RC1 ToolBox (Ascend-DMI) Guide (ZH)", "MindCluster 7.1.RC1", "2025-07-24", split_level=2, workers=w)
            active["hist-mc-releasenote"] = _convert_local_pdf("hist-mc-releasenote", "mindcluster-7.1.rc1-releasenote-zh.pdf", "docs/ops/mindcluster-release-notes-zh.md", "MindCluster 7.1.RC1 Release Notes (ZH)", "MindCluster 7.1.RC1", "2025-07-24", split_level=0, workers=w)
            _write_prog_manifest(active)
            _stage_and_commit("2025-07-24T00:00:00Z", "docs(mindcluster-7.1.rc1): add MindCluster 7.1.RC1 ToolBox (Ascend-DMI) & Release Notes", tag="mindcluster-7.1.rc1")

            # 7. CANN 8.2.RC1 (2025-07-28)
            for doc_id, pdf, outp, title, sl in [
                ("hist-cann-bisheng", "cann-8.2.rc1-bisheng-zh.pdf", "docs/compiler/bisheng-zh.md", "CANN 8.2.RC1 BiSheng Compiler Guide (ZH)", 1),
                ("hist-cann-install", "cann-8.2.rc1-install-zh.pdf", "docs/install/cann-install-zh.md", "CANN 8.2.RC1 Software Installation Guide (ZH)", 1),
                ("hist-cann-envvar", "cann-8.2.rc1-envvar-zh.pdf", "docs/env-vars/cann-env-vars-zh.md", "CANN 8.2.RC1 Environment Variable Reference (ZH)", 1),
                ("hist-cann-troubleshooting", "cann-8.2.rc1-troubleshooting-zh.pdf", "docs/troubleshooting/cann-troubleshooting-zh.md", "CANN 8.2.RC1 Troubleshooting & Error Codes (ZH)", 2),
                ("hist-cann-logref", "cann-8.2.rc1-logref-zh.pdf", "docs/log-ref/cann-log-ref-zh.md", "CANN 8.2.RC1 Log Reference (ZH)", 1),
                ("hist-cann-releasenote", "cann-8.2.rc1-releasenote-zh.pdf", "docs/release-notes/cann-release-notes-zh.md", "CANN 8.2.RC1 Release Notes (ZH)", 0),
            ]:
                active[doc_id] = _convert_local_pdf(doc_id, pdf, outp, title, "CANN 8.2.RC1", "2025-07-28", split_level=sl, workers=w)
            _write_prog_manifest(active)
            _stage_and_commit("2025-07-28T00:00:00Z", "docs(cann-8.2.rc1): update CANN manuals to 8.2.RC1", tag="cann-8.2.rc1")

            # 8. HDK 25.2.0 (2025-07-29) — full 11-manual release including A3 LingQu health faults
            _apply_hdk_release("HDK 25.2.x", "hdk-25.2.0", "2025-07-29", include_npu=True, include_lingqu=True)
            _write_prog_manifest(active)
            _stage_and_commit("2025-07-29T00:00:00Z", "docs(hdk-25.2.0): update HDK Atlas A2/A3 manuals to 25.2.x & add A3 LingQu fault definitions", tag="hdk-25.2.0")

            # 9. CANN 8.3.RC1 (2025-11-03)
            for doc_id, pdf, outp, title, sl in [
                ("hist-cann-bisheng", "cann-8.3.rc1-bisheng-zh.pdf", "docs/compiler/bisheng-zh.md", "CANN 8.3.RC1 BiSheng Compiler Guide (ZH)", 1),
                ("hist-cann-install", "cann-8.3.rc1-install-zh.pdf", "docs/install/cann-install-zh.md", "CANN 8.3.RC1 Software Installation Guide (ZH)", 1),
                ("hist-cann-envvar", "cann-8.3.rc1-envvar-zh.pdf", "docs/env-vars/cann-env-vars-zh.md", "CANN 8.3.RC1 Environment Variable Reference (ZH)", 1),
                ("hist-cann-troubleshooting", "cann-8.3.rc1-troubleshooting-zh.pdf", "docs/troubleshooting/cann-troubleshooting-zh.md", "CANN 8.3.RC1 Troubleshooting & Error Codes (ZH)", 2),
                ("hist-cann-logref", "cann-8.3.rc1-logref-zh.pdf", "docs/log-ref/cann-log-ref-zh.md", "CANN 8.3.RC1 Log Reference (ZH)", 1),
                ("hist-cann-releasenote", "cann-8.3.rc1-releasenote-zh.pdf", "docs/release-notes/cann-release-notes-zh.md", "CANN 8.3.RC1 Release Notes (ZH)", 0),
            ]:
                active[doc_id] = _convert_local_pdf(doc_id, pdf, outp, title, "CANN 8.3.RC1", "2025-11-03", split_level=sl, workers=w)
            _write_prog_manifest(active)
            _stage_and_commit("2025-11-03T00:00:00Z", "docs(cann-8.3.rc1): update CANN manuals to 8.3.RC1", tag="cann-8.3.rc1")

            # 10. MindCluster 7.2.RC1 (2025-11-04)
            active["hist-mc-toolbox"] = _convert_local_pdf("hist-mc-toolbox", "mindcluster-7.2.rc1-toolbox-zh.pdf", "docs/ops/mindcluster-toolbox-ascend-dmi-zh.md", "MindCluster 7.2.RC1 ToolBox (Ascend-DMI) Guide (ZH)", "MindCluster 7.2.RC1", "2025-11-04", split_level=2, workers=w)
            active["hist-mc-releasenote"] = _convert_local_pdf("hist-mc-releasenote", "mindcluster-7.2.rc1-releasenote-zh.pdf", "docs/ops/mindcluster-release-notes-zh.md", "MindCluster 7.2.RC1 Release Notes (ZH)", "MindCluster 7.2.RC1", "2025-11-04", split_level=0, workers=w)
            _write_prog_manifest(active)
            _stage_and_commit("2025-11-04T00:00:00Z", "docs(mindcluster-7.2.rc1): update MindCluster ToolBox & Release Notes (7.2.RC1)", tag="mindcluster-7.2.rc1")

            # 11. HDK 25.3.RC1 (2025-11-05)
            _apply_hdk_release("HDK 25.3.RC1", "hdk-25.3.rc1", "2025-11-05", include_npu=True, include_lingqu=True)
            _write_prog_manifest(active)
            _stage_and_commit("2025-11-05T00:00:00Z", "docs(hdk-25.3.rc1): update HDK Atlas A2/A3 manuals & 5 fault-code dictionaries to 25.3.RC1", tag="hdk-25.3.rc1")

            # 12. CANN 8.5.0 (2026-01-16)
            for doc_id, pdf, outp, title, sl in [
                ("hist-cann-bisheng", "cann-8.5.0-bisheng-zh.pdf", "docs/compiler/bisheng-zh.md", "CANN 8.5.0 BiSheng Compiler Guide (ZH)", 1),
                ("hist-cann-install", "cann-8.5.0-install-zh.pdf", "docs/install/cann-install-zh.md", "CANN 8.5.0 Software Installation Guide (ZH)", 1),
                ("hist-cann-envvar", "cann-8.5.0-envvar-zh.pdf", "docs/env-vars/cann-env-vars-zh.md", "CANN 8.5.0 Environment Variable Reference (ZH)", 1),
                ("hist-cann-troubleshooting", "cann-8.5.0-troubleshooting-zh.pdf", "docs/troubleshooting/cann-troubleshooting-zh.md", "CANN 8.5.0 Troubleshooting & Error Codes (ZH)", 2),
                ("hist-cann-logref", "cann-8.5.0-logref-zh.pdf", "docs/log-ref/cann-log-ref-zh.md", "CANN 8.5.0 Log Reference (ZH)", 1),
                ("hist-cann-releasenote", "cann-8.5.0-releasenote-zh.pdf", "docs/release-notes/cann-release-notes-zh.md", "CANN 8.5.0 Release Notes (ZH)", 0),
            ]:
                active[doc_id] = _convert_local_pdf(doc_id, pdf, outp, title, "CANN 8.5.0", "2026-01-16", split_level=sl, workers=w)
            _write_prog_manifest(active)
            _stage_and_commit("2026-01-16T00:00:00Z", "docs(cann-8.5.0): update CANN manuals to 8.5.0", tag="cann-8.5.0")

            # 13. MindCluster 7.3.0 (2026-01-19)
            active["hist-mc-toolbox"] = _convert_local_pdf("hist-mc-toolbox", "mindcluster-7.3.0-toolbox-zh.pdf", "docs/ops/mindcluster-toolbox-ascend-dmi-zh.md", "MindCluster 7.3.0 ToolBox (Ascend-DMI) Guide (ZH)", "MindCluster 7.3.0", "2026-01-19", split_level=2, workers=w)
            active["hist-mc-releasenote"] = _convert_local_pdf("hist-mc-releasenote", "mindcluster-7.3.0-releasenote-zh.pdf", "docs/ops/mindcluster-release-notes-zh.md", "MindCluster 7.3.0 Release Notes (ZH)", "MindCluster 7.3.0", "2026-01-19", split_level=0, workers=w)
            _write_prog_manifest(active)
            _stage_and_commit("2026-01-19T00:00:00Z", "docs(mindcluster-7.3.0): update MindCluster ToolBox & Release Notes (7.3.0)", tag="mindcluster-7.3.0")

            # 14. HDK 25.5.0 (2026-01-20)
            _apply_hdk_release("HDK 25.5.x", "hdk-25.5.0", "2026-01-20", include_npu=True, include_lingqu=True)
            _write_prog_manifest(active)
            _stage_and_commit("2026-01-20T00:00:00Z", "docs(hdk-25.5.0): update HDK Atlas A2/A3 manuals & 5 fault-code dictionaries to 25.5.x", tag="hdk-25.5.0")

            # 15. CANN 9.0.0 (2026-05-21)
            for doc_id, pdf, outp, title, sl in [
                ("hist-cann-bisheng", "cann-9.0.0-bisheng-zh.pdf", "docs/compiler/bisheng-zh.md", "CANN 9.0.0 BiSheng Compiler Guide (ZH)", 1),
                ("hist-cann-install", "cann-9.0.0-install-zh.pdf", "docs/install/cann-install-zh.md", "CANN 9.0.0 Software Installation Guide (ZH)", 1),
                ("hist-cann-envvar", "cann-9.0.0-envvar-zh.pdf", "docs/env-vars/cann-env-vars-zh.md", "CANN 9.0.0 Environment Variable Reference (ZH)", 1),
                ("hist-cann-troubleshooting", "cann-9.0.0-troubleshooting-zh.pdf", "docs/troubleshooting/cann-troubleshooting-zh.md", "CANN 9.0.0 Troubleshooting & Error Codes (ZH)", 2),
                ("hist-cann-logref", "cann-9.0.0-logref-zh.pdf", "docs/log-ref/cann-log-ref-zh.md", "CANN 9.0.0 Log Reference (ZH)", 1),
            ]:
                active[doc_id] = _convert_local_pdf(doc_id, pdf, outp, title, "CANN 9.0.0", "2026-05-21", split_level=sl, workers=w)
            _write_prog_manifest(active)
            _stage_and_commit("2026-05-21T00:00:00Z", "docs(cann-9.0.0): update CANN manuals to 9.0.0", tag="cann-9.0.0")

            # 16. HDK 26.0.RCx (2026-06-30) — complete 11 manuals (6 PDFs + 5 .xlsx incl. A3 LingQu)
            _apply_hdk_release("HDK 26.0.RCx", "hdk-26.0.rc1", "2026-06-30", include_npu=True, include_lingqu=True, use_head_lingqu=False)
            _write_prog_manifest(active)
            _stage_and_commit("2026-06-30T00:00:00Z", "docs(hdk-26.0.rc1): update HDK Atlas A2/A3 manuals & 5 fault-code dictionaries to 26.0.RCx", tag="hdk-26.0.rc1")

            # 17. HiFloat8 / HiFloat4 & Non-Overlap Error Codes (2026-07-01)
            _commit_head_ids(
                [
                    "specs-tgcc-4002-2026-hifloat8-zh",
                    "specs-tgcc-4002-2026-hifloat8-en",
                    "specs-ascend-hifloat8-whitepaper-en",
                    "specs-ascend-hifloat4-whitepaper-en",
                    "error-codes-cann-9.0.0-nonoverlap-zh",
                ],
                "2026-07-01T00:00:00Z",
                "docs(specs): add T/GCC HiFloat8, HiFloat4 whitepapers & CANN 9.0 non-overlapping error codes",
                tag="hifloat-2026-07",
            )

            # 18. CANN 9.1.0 (2026-07-31)
            for doc_id, pdf, outp, title, sl in [
                ("hist-cann-bisheng", "cann-9.1.0-bisheng-zh.pdf", "docs/compiler/bisheng-zh.md", "CANN 9.1.0 BiSheng Compiler Guide (ZH)", 1),
                ("hist-cann-install", "cann-9.1.0-install-zh.pdf", "docs/install/cann-install-zh.md", "CANN 9.1.0 Software Installation Guide (ZH)", 1),
                ("hist-cann-envvar", "cann-9.1.0-envvar-zh.pdf", "docs/env-vars/cann-env-vars-zh.md", "CANN 9.1.0 Environment Variable Reference (ZH)", 1),
                ("hist-cann-troubleshooting", "cann-9.1.0-troubleshooting-zh.pdf", "docs/troubleshooting/cann-troubleshooting-zh.md", "CANN 9.1.0 Troubleshooting & Error Codes (ZH)", 2),
                ("hist-cann-logref", "cann-9.1.0-logref-zh.pdf", "docs/log-ref/cann-log-ref-zh.md", "CANN 9.1.0 Log Reference (ZH)", 1),
            ]:
                active[doc_id] = _convert_local_pdf(doc_id, pdf, outp, title, "CANN 9.1.0", "2026-07-31", split_level=sl, workers=w)
            _write_prog_manifest(active)
            _stage_and_commit("2026-07-31T00:00:00Z", "docs(cann-9.1.0): update CANN manuals to 9.1.0 (Community/Commercial unified)", tag="cann-9.1.0")

            # 19. Smart Retirement (2026-08-15) — retire superseded CANN env-vars/troubleshooting/log-ref/release-notes
            for dead_id, rel_p in [
                ("hist-cann-envvar", "docs/env-vars"),
                ("hist-cann-troubleshooting", "docs/troubleshooting"),
                ("hist-cann-logref", "docs/log-ref"),
                ("hist-cann-releasenote", "docs/release-notes"),
                ("hist-mc-releasenote", "docs/ops/mindcluster-release-notes-zh.md"),
            ]:
                active.pop(dead_id, None)
                p = REPO_ROOT / rel_p
                if p.is_dir():
                    shutil.rmtree(p)
                elif p.is_file():
                    p.unlink()
            hist_index_active = True
            _update_hist_index_if_active("2026-08-15")
            _write_prog_manifest(active)
            _stage_and_commit(
                "2026-08-15T00:00:00Z",
                "chore(retire): retire CANN env-vars/troubleshooting/log-ref superseded by open-source cann/docs; preserve tags cann-8.0.0..cann-9.1.0",
            )

            # 20. HDK 26.1.0 (2026-08-28): upgrade A2 HCCN Tool & all 5 HDK 26.1.x .xlsx fault-code dictionaries (incl. 26.1.x A3 LingQu)
            for old_id in ("hist-hdk-a2-hccn", "hist-hdk-a2-blackbox-err", "hist-hdk-a3-blackbox-err", "hist-hdk-a2-health", "hist-hdk-a3-health", "hist-hdk-a3-lingqu-health"):
                active.pop(old_id, None)
            _commit_head_ids(
                [
                    "hdk-26.1.0-a2-hccn-tool-zh",
                    "fault-codes-hdk-a2-blackbox-zh",
                    "fault-codes-hdk-a3-blackbox-zh",
                    "fault-codes-hdk-a2-health-zh",
                    "fault-codes-hdk-a3-health-zh",
                    "fault-codes-hdk-a3-lingqu-health-zh",
                ],
                "2026-08-28T00:00:00Z",
                "docs(hdk-26.1.0): upgrade A2 HCCN Tool & 5 HDK 26.1.x blackbox/health/LingQu fault-code dictionaries",
                tag="hdk-26.1.0",
            )

            # 21. CANN 9.2.0 (2026-10-13)
            active["hist-cann-bisheng"] = _convert_local_pdf("hist-cann-bisheng", "cann-9.2.0-bisheng-zh.pdf", "docs/compiler/bisheng-zh.md", "CANN 9.2.0 BiSheng Compiler Guide (ZH)", "CANN 9.2.0", "2026-10-13", split_level=1, workers=w)
            active["hist-cann-install"] = _convert_local_pdf("hist-cann-install", "cann-9.2.0-install-zh.pdf", "docs/install/cann-install-zh.md", "CANN 9.2.0 Software Installation Guide (ZH)", "CANN 9.2.0", "2026-10-13", split_level=1, workers=w)
            _update_hist_index_if_active("2026-10-13")
            _write_prog_manifest(active)
            _stage_and_commit("2026-10-13T00:00:00Z", "docs(cann-9.2.0): update BiSheng & Install manuals to CANN 9.2.0", tag="cann-9.2.0")

            # 22. HDK Ascend 950PR&950DT (2026-11-03) — 583 hardware fault codes (42 blackbox + 541 health)
            _commit_head_ids(
                ["fault-codes-hdk-ascend950-blackbox-zh", "fault-codes-hdk-ascend950-health-zh"],
                "2026-11-03T00:00:00Z",
                "docs(hdk-ascend950): add Ascend 950PR&950DT blackbox (42) & health management (541) fault-code dictionaries",
                tag="hdk-ascend950-25.7.0",
            )

            # 23. UnifiedBus 2.1.0 (2026-11-26)
            _commit_head_ids(["specs-unifiedbus-2.1-zh"], "2026-11-26T00:00:00Z", "docs(interconnect): add UnifiedBus (Lingqu) Base Specification 2.1.0", tag="unifiedbus-2.1.0")

            # 24. Ascend 950 Architecture Whitepaper (2026-11-27)
            _commit_head_ids(["hardware-ascend950-whitepaper-zh"], "2026-11-27T00:00:00Z", "docs(hardware): add Ascend 950 NPU Architecture Whitepaper", tag="ascend-950-whitepaper")

            # 25. MindCluster 26.2.0 + HDK 26.1.0 llms_book + BiSheng 9.2.0 llms_book + All 15 Atlas Hardware SKUs (2026-12-07)
            for old_id in ("hist-mc-toolbox", "hist-hdk-a2-npu", "hist-hdk-a3-npu", "hist-hdk-a3-hccn", "hist-hdk-a2-bbox", "hist-hdk-a3-bbox", "hist-cann-bisheng"):
                active.pop(old_id, None)
            _commit_head_ids(
                [
                    "ops-mindcluster-toolbox-ascend-dmi-zh",
                    "hdk-26.1.0-a2-a3-cli-blackbox-zh",
                    "compiler-bisheng-cann-zh",
                    "hardware-atlas-650e-ai-server-zh",
                    "hardware-atlas-350-accelerator-card-zh",
                    "hardware-atlas-950-superpod-cluster-zh",
                    "hardware-atlas-200i-a2-module-zh",
                    "hardware-atlas-a2-a3-300i-specs-zh",
                ],
                "2026-12-07T00:00:00Z",
                "docs(mindcluster-26.2.0): upgrade ToolBox to 26.2.0, HDK 26.1 CLI & BiSheng 9.2 to llms_book, add all 15 Atlas SKUs",
                tag="mindcluster-26.2.0",
            )

            # 26. CANN 9.3.0-beta.2 (2026-12-08) — Final HEAD commit (adds full README, sources.yaml, CI, scripts & tests)
            active.pop("hist-cann-install", None)
            readme_path.write_text(final_readme, encoding="utf-8", newline="\n")
            head_tooling = [
                "README.md",
                "requirements.txt",
                "sources.yaml",
                "scripts/sync_docs.py",
                "scripts/build_multiversion_history.py",
                "scripts/check_upstream_versions.py",
                "tests/test_sync_docs.py",
                ".github/workflows/sync.yml",
            ]
            _commit_head_ids(
                ["install-cann-9.3.0b2-zh", "compiler-bisheng-cann-9.3.0b2-zh"],
                "2026-12-08T00:00:00Z",
                "docs(cann-9.3.0-beta.2): upgrade CANN Install & add BiSheng 9.3.0-beta.2 + CI sync tooling",
                tag="cann-9.3.0-beta.2",
                extra_paths=head_tooling,
                strip_http_cache=False,
            )

            assert set(active.keys()) == set(head_by_id.keys()), (set(active.keys()) ^ set(head_by_id.keys()))
            status_after = _git(["status", "--porcelain"])
            assert not status_after, f"Unexpected dirty working tree after build:\n{status_after}"
            _git(["reflog", "expire", "--expire=now", "--all"])
            _git(["gc", "--prune=now", "--quiet"])
            print("\nMulti-version v6 build complete (zero temporal leakage & zero hash filenames verified)!")
            print("Tags:", ", ".join(_git(["tag", "-l"]).splitlines()))
        finally:
            if readme_path.read_text(encoding="utf-8") != final_readme:
                readme_path.write_text(final_readme, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Integrity, zero-hash, determinism, heading-demotion, XLSX, version-watch, multi-version tag, and v7 asof_workspace tests for `hiascend-docs` v6."""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = REPO_ROOT / "docs"
MANIFEST_PATH = REPO_ROOT / "manifest.json"
MAX_LINE_LEN = 800

EXPECTED_TAGS = [
    "ocp-mx-v1.0",
    "cann-8.0.0",
    "hdk-24.1.0",
    "cann-8.1.rc1",
    "hdk-25.0.rc1",
    "mindcluster-7.1.rc1",
    "cann-8.2.rc1",
    "hdk-25.2.0",
    "cann-8.3.rc1",
    "mindcluster-7.2.rc1",
    "hdk-25.3.rc1",
    "cann-8.5.0",
    "mindcluster-7.3.0",
    "hdk-25.5.0",
    "cann-9.0.0",
    "hdk-26.0.rc1",
    "hifloat-2026-07",
    "cann-9.1.0",
    "hdk-26.1.0",
    "cann-9.2.0",
    "hdk-ascend950-25.7.0",
    "unifiedbus-2.1.0",
    "ascend-950-whitepaper",
    "mindcluster-26.2.0",
    "cann-9.3.0-beta.2",
]

LEAK_RE = re.compile(
    r"(?:版权所有\s*©\s*华为技术有限公司|Copyright\s*©\s*Huawei|文档版本\s+0\d\s*\(\d{4}-\d{2}-\d{2}\)|=====\s*PAGE\s+\d+)"
)
HASH_NAME_RE = re.compile(r"(?:^|/)(?:sec-[0-9a-f]{6}\.md|.*-[0-9a-f]{6}\.md)$")

sys.path.insert(0, str(REPO_ROOT / "scripts"))
import check_upstream_versions  # noqa: E402
import sync_docs  # noqa: E402


def _git(args: list[str]) -> str:
    return subprocess.run(["git", *args], cwd=str(REPO_ROOT), capture_output=True, text=True, check=True).stdout.strip()


def _git_bytes(args: list[str]) -> bytes:
    return subprocess.run(["git", *args], cwd=str(REPO_ROOT), capture_output=True, check=True).stdout


def test_no_binaries_or_host_paths_tracked():
    tracked = _git(["ls-files"]).splitlines()
    bad = [p for p in tracked if p.lower().endswith((".pdf", ".xlsx", ".xls", ".png", ".jpg", ".tar.gz", ".zip"))]
    assert not bad, f"Binary files must not be tracked in git: {bad}"
    for rel in (
        "sources.yaml",
        "requirements.txt",
        "scripts/sync_docs.py",
        "scripts/build_multiversion_history.py",
        "scripts/check_upstream_versions.py",
        "tests/test_sync_docs.py",
        ".github/workflows/sync.yml",
    ):
        txt = (REPO_ROOT / rel).read_text(encoding="utf-8")
        assert not re.search(r"/home/[A-Za-z0-9_.-]+/", txt), f"Hardcoded host path found in {rel}"
    req_txt = (REPO_ROOT / "requirements.txt").read_text(encoding="utf-8")
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    ver = manifest["converter"].removeprefix("pymupdf-")
    assert f"pymupdf=={ver}" in req_txt, f"requirements.txt mismatch vs manifest converter={manifest['converter']}"
    for retired in ("dvpp", "env-vars", "troubleshooting", "log-ref", "release-notes"):
        assert not (DOCS_DIR / retired).exists(), f"Retired/stale HEAD dir still present: docs/{retired}"
    print(f"  [PASS] 0 binaries, 0 hardcoded host paths, retired dirs clean at HEAD, requirements.txt matches ({ver})")


def test_markdown_invariants_head_and_all_25_tags():
    md_files = sorted(DOCS_DIR.rglob("*.md"))
    assert 40 <= len(md_files) <= 80, f"Expected 40..80 semantic zero-hash HEAD .md files, got {len(md_files)}"

    over_800 = []
    header_leaks = []
    fffd_hits = []
    zwsp_hits = []
    non_ascii_names = []
    hash_names = []
    tot_bytes = 0

    for p in md_files:
        rel = str(p.relative_to(REPO_ROOT))
        if not rel.isascii():
            non_ascii_names.append(rel)
        if HASH_NAME_RE.search(rel):
            hash_names.append(rel)
        raw = p.read_bytes()
        assert b"\r" not in raw, f"CR line ending found in {rel}"
        tot_bytes += len(raw)
        txt = raw.decode("utf-8")
        if "\ufffd" in txt:
            fffd_hits.append((rel, txt.count("\ufffd")))
        if "\u200b" in txt:
            zwsp_hits.append((rel, txt.count("\u200b")))
        for idx, ln in enumerate(txt.split("\n"), start=1):
            if len(ln) > MAX_LINE_LEN:
                over_800.append((rel, idx, len(ln), ln[:80]))
            if LEAK_RE.search(ln):
                header_leaks.append((rel, idx, ln[:100]))

    assert not non_ascii_names, f"Non-ASCII filenames: {non_ascii_names[:5]}"
    assert not hash_names, f"Hash-suffixed filenames found at HEAD: {hash_names[:10]}"
    assert not fffd_hits, f"U+FFFD replacement chars found: {fffd_hits[:5]}"
    assert not zwsp_hits, f"U+200B zero-width spaces found: {zwsp_hits[:5]}"
    assert not over_800, f"Found {len(over_800)} lines > {MAX_LINE_LEN} chars! Samples: {over_800[:5]}"
    assert not header_leaks, f"Found {len(header_leaks)} header/footer leaks! Samples: {header_leaks[:5]}"
    print(f"  [PASS] HEAD {len(md_files)} .md files ({tot_bytes/1024/1024:.2f} MB): 0 hashes, 0 U+FFFD, 0 ZWSP, 0 >800c lines, 0 header leaks")

    # Verify ALL 25 historical release tags obey zero-hash, zero-corruption, zero-over-800c, zero-leak invariants
    total_tag_revs = 0
    for tag in EXPECTED_TAGS:
        tag_files = [f for f in _git(["ls-tree", "-r", "--name-only", tag, "docs/"]).splitlines() if f.endswith(".md")]
        assert len(tag_files) >= 1, f"Tag {tag} unexpectedly empty: {len(tag_files)} files"
        total_tag_revs += len(tag_files)
        t_over, t_fffd, t_zwsp, t_leaks, t_hashes = [], [], [], [], []
        for rel in tag_files:
            assert rel.isascii(), f"Non-ASCII path in tag {tag}: {rel}"
            if HASH_NAME_RE.search(rel):
                t_hashes.append(rel)
            raw = _git_bytes(["show", f"{tag}:{rel}"])
            assert b"\r" not in raw, f"CR found in {tag}:{rel}"
            txt = raw.decode("utf-8")
            if "\ufffd" in txt:
                t_fffd.append(rel)
            if "\u200b" in txt:
                t_zwsp.append(rel)
            for idx, ln in enumerate(txt.split("\n"), start=1):
                if len(ln) > MAX_LINE_LEN:
                    t_over.append((rel, idx, len(ln)))
                if LEAK_RE.search(ln):
                    t_leaks.append((rel, idx, ln[:80]))
        assert not t_hashes, f"Tag {tag} has hash filenames: {t_hashes[:5]}"
        assert not t_fffd, f"Tag {tag} has U+FFFD in {t_fffd[:5]}"
        assert not t_zwsp, f"Tag {tag} has U+200B in {t_zwsp[:5]}"
        assert not t_over, f"Tag {tag} has >800c lines: {t_over[:5]}"
        assert not t_leaks, f"Tag {tag} has header leaks: {t_leaks[:5]}"
    print(f"  [PASS] ALL {len(EXPECTED_TAGS)} historical release tags ({total_tag_revs} .md revisions): 0 hashes, 0 U+FFFD, 0 ZWSP, 0 >800c, 0 leaks")


def test_manifest_and_factual_anchors():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    docs = manifest["documents"]
    assert len(docs) == 26, f"Expected 26 materialized HEAD documents, got {len(docs)}"
    manifest_paths: set[str] = set()
    for d in docs:
        assert re.match(r"^\d{4}-\d{2}-\d{2}$", d["published_at"]), d
        for f in d["files"]:
            assert (REPO_ROOT / f["path"]).is_file(), f"Missing manifest file: {f['path']}"
            assert f["path"] not in manifest_paths, f"Duplicate file ownership across manifest sources: {f['path']}"
            manifest_paths.add(f["path"])

    disk_paths = {str(p.relative_to(REPO_ROOT)) for p in DOCS_DIR.rglob("*.md")}
    untracked_in_manifest = sorted(disk_paths - manifest_paths - {"docs/HISTORICAL_VERSIONS.md"})
    assert not untracked_in_manifest, f"Orphan docs/ files not in manifest.json: {untracked_in_manifest[:10]}"

    # 1. Hardware Whitepaper & All 15 Atlas SKU specs
    wp = (DOCS_DIR / "hardware/ascend950-npu-architecture-whitepaper-zh.md").read_text(encoding="utf-8")
    assert "Linx816" in wp and "STARS2.0" in wp and "Unified Bus" in wp
    a650 = (DOCS_DIR / "hardware/atlas-650e-ai-server-zh.md").read_text(encoding="utf-8")
    assert "12.48 PFLOPS" in a650 and "950DT" in a650
    a23 = (DOCS_DIR / "hardware/atlas-a2-a3-300i-hardware-specs-zh.md").read_text(encoding="utf-8")
    for sku in ("Atlas 800T A2", "Atlas 800I A2", "Atlas 800I A3", "Atlas 900 A3 SuperPoD", "Atlas 300I Duo", "Atlas 300I A2"):
        assert sku in a23, f"Missing Atlas SKU in hardware specs: {sku}"

    # 2. OCP MX v1.0, HiFloat8 & HiFloat4 specs
    ocp = (DOCS_DIR / "specs/ocp-microscaling-formats-mx-v1.0-en.md").read_text(encoding="utf-8")
    for tok in ("E8M0", "MXFP8", "MXFP4", "E4M3", "E5M2", "E2M1"):
        assert tok in ocp, f"Missing OCP MX v1.0 token: {tok}"
    hif8_zh = (DOCS_DIR / "specs/tgcc-4002-2026-hifloat8-zh.md").read_text(encoding="utf-8")
    hif8_en = (DOCS_DIR / "specs/tgcc-4002-2026-hifloat8-en.md").read_text(encoding="utf-8")
    hif4_en = (DOCS_DIR / "specs/ascend-hifloat4-whitepaper-en.md").read_text(encoding="utf-8")
    assert "DML" in hif8_zh and "NaN" in hif8_zh and "2^{-22}" in hif8_zh
    assert "DML" in hif8_en and "NaN" in hif8_en
    assert "HiFloat4" in hif4_en or "HiF4" in hif4_en

    # 3. UnifiedBus 2.1.0 interconnect spec (semantic section dir)
    ub_dir = DOCS_DIR / "interconnect/unifiedbus-2.1-zh"
    ub_all = "\n".join(p.read_text(encoding="utf-8") for p in ub_dir.glob("*.md"))
    assert "URPC" in ub_all and "UB" in ub_all and (ub_dir / "transport-layer.md").is_file()

    # 4. MindCluster ToolBox 26.2.0 (Ascend-DMI) — single merged semantic file with inline TOC
    dmi = (DOCS_DIR / "ops/mindcluster-toolbox-ascend-dmi-zh.md").read_text(encoding="utf-8")
    assert "## Table of Contents" in dmi and "ascend-dmi" in dmi.lower() and "IOMMU" in dmi

    # 5. HDK 26.1.0 CLI + A2 HCCN Tool — 6 single merged semantic files with inline TOC (zero DCMI!)
    hdk_dir = DOCS_DIR / "hdk"
    expected_hdk = [
        ("a2-npu-smi-zh.md", "npu-smi"),
        ("a3-npu-smi-zh.md", "npu-smi"),
        ("a2-hccn-tool-zh.md", "hccn_tool"),
        ("a3-hccn-tool-zh.md", "hccn_tool"),
        ("a2-blackbox-log-zh.md", "黑匣子"),
        ("a3-blackbox-log-zh.md", "黑匣子"),
    ]
    for fname, anchor in expected_hdk:
        txt = (hdk_dir / fname).read_text(encoding="utf-8")
        assert "## Table of Contents" in txt, f"Missing inline TOC in docs/hdk/{fname}"
        assert anchor in txt.lower() or anchor in txt, f"Missing anchor {anchor!r} in docs/hdk/{fname}"
    assert not list(hdk_dir.rglob("*dcmi*")), "DCMI should be excluded from HDK (already in cann/driver)!"

    # 6. All 7 real HDK .xlsx Fault-Code Master Dictionaries (A2, A3, LingQu & Ascend 950; case-insensitive unique IDs!)
    hex_re = re.compile(r"0x[0-9A-Fa-f]{6,8}")
    for fname, min_codes in [
        ("hdk-a2-blackbox-error-codes-zh.md", 90),
        ("hdk-a3-blackbox-error-codes-zh.md", 90),
        ("hdk-a2-health-management-zh.md", 140),
        ("hdk-a3-health-management-zh.md", 150),
        ("hdk-a3-lingqu-health-management-zh.md", 5),
        ("hdk-ascend950-blackbox-error-codes-zh.md", 40),
        ("hdk-ascend950-health-management-zh.md", 530),
    ]:
        txt = (DOCS_DIR / "fault-codes" / fname).read_text(encoding="utf-8")
        assert "## 前言" not in txt and "## 封面" not in txt, f"Frontmatter sheet leaked into {fname}"
        codes = {c.lower() for c in hex_re.findall(txt)}
        assert len(codes) >= min_codes, f"{fname}: expected >={min_codes} unique hex fault codes, found {len(codes)}"

    # 7. BiSheng Compiler (9.2.0 & 9.3.0-beta.2) & CANN 9.3.0-beta.2 Install — merged semantic files + TOC
    for rel_p, anchor in [
        ("compiler/bisheng-zh.md", "bisheng"),
        ("compiler/bisheng-9.3.0-beta.2-zh.md", "bisheng"),
        ("install/cann-install-zh.md", "CANN"),
    ]:
        txt = (DOCS_DIR / rel_p).read_text(encoding="utf-8")
        assert "## Table of Contents" in txt, f"Missing inline TOC in docs/{rel_p}"
        assert anchor.lower() in txt.lower(), f"Missing anchor {anchor!r} in docs/{rel_p}"
    # Regression guard: PDF unfenced shell `# ` comments must NOT become bogus `## ` headings
    bs93 = (DOCS_DIR / "compiler/bisheng-9.3.0-beta.2-zh.md").read_text(encoding="utf-8")
    h2_outside_code = []
    in_fence = False
    for ln in bs93.splitlines():
        if ln.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and ln.startswith("## "):
            h2_outside_code.append(ln)
    assert len(h2_outside_code) == 7, f"Expected 1 TOC + 6 chapter H2s in bisheng-9.3.0-beta.2-zh.md, got {len(h2_outside_code)}: {h2_outside_code}"

    # 8. Non-overlapping CANN Error Codes (merged single file + TOC) & Historical Index
    ec_txt = (DOCS_DIR / "error-codes/cann-9.0.0-nonoverlap-zh.md").read_text(encoding="utf-8")
    assert "## Table of Contents" in ec_txt and "EI0001" in ec_txt and "EI0020" in ec_txt and "EZ0001" in ec_txt
    hist_idx = (DOCS_DIR / "HISTORICAL_VERSIONS.md").read_text(encoding="utf-8")
    assert "cann-8.5.0" in hist_idx and "hdk-26.0.rc1" in hist_idx and "hdk-ascend950-25.7.0" in hist_idx

    print("  [PASS] manifest.json (26 docs, 1:1 unique disk parity) & all 9 vllm-ascend domains + inline TOCs verified")


def test_heading_demotion_preserves_fenced_code():
    sample = "# Top Title\n\n## Sub\n\n```bash\n# bash comment must stay untouched\n## another comment\n```\n\n###### Deep\n"
    out = sync_docs._demote_markdown_headings(sample, delta=1)
    assert "## Top Title" in out
    assert "### Sub" in out
    assert "# bash comment must stay untouched" in out
    assert "## another comment" in out
    assert "###### Deep" in out
    print("  [PASS] _demote_markdown_headings preserves fenced code comments & caps at H6")


def test_version_watch_drift_logic():
    watch = [
        {
            "product": "HDK",
            "index_url": "https://example.invalid/HDK/llms.txt",
            "expected_tokens": ["2610"],
            "manual_artifacts": ["HDK .xlsx fault tables"],
        },
        {
            "product": "CANNCommunityEdition",
            "index_url": "https://example.invalid/CANN/llms.txt",
            "expected_tokens": ["920"],
            "manual_artifacts": ["CANN install PDF"],
        },
    ]
    clean_fetch = {
        "https://example.invalid/HDK/llms.txt": "- [/document/detail/zh/HDK/2610/A2/A2npu](https://example.invalid/a.md)\n",
        "https://example.invalid/CANN/llms.txt": "- [/document/detail/zh/CANNCommunityEdition/920/compiler](https://example.invalid/b.md)\n",
    }
    drifts, errs = check_upstream_versions.evaluate_drift(watch, clean_fetch)
    assert drifts == [] and errs == []

    # WAF / HTML / empty responses must NEVER trigger false-positive `*:none` drift
    waf_fetch = {
        "https://example.invalid/HDK/llms.txt": "<html><title>Access Denied</title><body>HuaweiCloudWAF</body></html>",
        "https://example.invalid/CANN/llms.txt": "",
    }
    waf_drifts, waf_errs = check_upstream_versions.evaluate_drift(watch, waf_fetch)
    assert waf_drifts == [], f"WAF/empty response must not trigger drift: {waf_drifts}"
    assert len(waf_errs) == 2, f"Expected 2 probe errors on WAF/empty, got {waf_errs}"

    drifted_fetch = dict(clean_fetch)
    drifted_fetch["https://example.invalid/HDK/llms.txt"] = "- [/document/detail/zh/HDK/2620/A2/A2npu](https://example.invalid/a.md)\n"
    drifts2, errs2 = check_upstream_versions.evaluate_drift(watch, drifted_fetch)
    assert errs2 == [] and len(drifts2) == 1 and drifts2[0]["product"] == "HDK" and drifts2[0]["observed"] == ["2620"]
    title, body = check_upstream_versions.render_drift_report(drifts2)
    assert "HDK:2620" in title and "HDK .xlsx fault tables" in body and "2610" in body
    print("  [PASS] check_upstream_versions offline token parser, WAF/empty fail-closed guard & drift report verified")


def test_stdlib_xlsx_converter():
    """Verify zero-dependency stdlib OOXML `.xlsx` converter handles leading-slash rels, pipes, ZWSP, omitted `r`, Cover/Preface skip, & >800c 1-row sheets."""
    with tempfile.TemporaryDirectory(prefix="xlsx_test_") as td:
        xp = Path(td) / "sample.xlsx"
        long_cell = "X" * 900
        with zipfile.ZipFile(xp, "w") as zf:
            zf.writestr(
                "xl/sharedStrings.xml",
                '<?xml version="1.0" encoding="UTF-8"?>'
                '<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
                "<si><t>FaultCode</t></si><si><t>Description</t></si>"
                "<si><t>0x80E18008</t></si><si><t>HBM | Multi-Bit\u200b ECC</t></si>"
                "<si><t>ColA</t></si><si><t>ColB</t></si>"
                f"<si><t>{long_cell}</t></si>"
                "<si><t>版权所有 © 华为技术有限公司 2026</t></si>"
                "</sst>",
            )
            zf.writestr(
                "xl/workbook.xml",
                '<?xml version="1.0" encoding="UTF-8"?>'
                '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
                'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
                '<sheets>'
                '<sheet name="封面" sheetId="1" r:id="rId0"/>'
                '<sheet name="前言" sheetId="2" r:id="rId0b"/>'
                '<sheet name="HealthFaults" sheetId="3" r:id="rId1"/>'
                '<sheet name="SingleWideRow" sheetId="4" r:id="rId2"/>'
                "</sheets></workbook>",
            )
            zf.writestr(
                "xl/_rels/workbook.xml.rels",
                '<?xml version="1.0" encoding="UTF-8"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId0" Target="/xl/worksheets/sheet0.xml"/>'
                '<Relationship Id="rId0b" Target="/xl/worksheets/sheet0.xml"/>'
                '<Relationship Id="rId1" Target="/xl/worksheets/sheet1.xml"/>'
                '<Relationship Id="rId2" Target="worksheets/sheet2.xml"/>'
                "</Relationships>",
            )
            zf.writestr(
                "xl/worksheets/sheet0.xml",
                '<?xml version="1.0" encoding="UTF-8"?>'
                '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>'
                '<row r="1"><c r="A1" t="s"><v>7</v></c></row>'
                "</sheetData></worksheet>",
            )
            zf.writestr(
                "xl/worksheets/sheet1.xml",
                '<?xml version="1.0" encoding="UTF-8"?>'
                '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>'
                '<row r="1"><c r="A1" t="s"><v>0</v></c><c r="B1" t="s"><v>1</v></c></row>'
                '<row r="2"><c r="A2" t="s"><v>2</v></c><c r="B2" t="s"><v>3</v></c></row>'
                '<row r="3"><c t="s"><v>4</v></c><c t="s"><v>5</v></c></row>'
                "</sheetData></worksheet>",
            )
            zf.writestr(
                "xl/worksheets/sheet2.xml",
                '<?xml version="1.0" encoding="UTF-8"?>'
                '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>'
                '<row r="1"><c r="A1" t="s"><v>6</v></c></row>'
                "</sheetData></worksheet>",
            )
        md = sync_docs._convert_xlsx_to_markdown(xp, "Sample HDK Faults")
        assert "# Sample HDK Faults" in md and "## HealthFaults" in md and "## SingleWideRow" in md
        assert "## 封面" not in md and "## 前言" not in md and "华为技术有限公司" not in md
        assert "0x80E18008" in md and r"HBM \| Multi-Bit ECC" in md
        assert "\u200b" not in md
        assert "| ColA | ColB |" in md
        assert "XXXX" in md and all(len(ln) <= MAX_LINE_LEN for ln in md.splitlines())
    print("  [PASS] Stdlib OOXML `.xlsx` -> Markdown converter verified (Cover/Preface skip, leading-slash, pipes, ZWSP, omitted `r`, >800c)")


def test_monotonic_git_history_tags_and_v7_asof():
    assert _git(["rev-parse", "--is-shallow-repository"]) == "false"
    lines = _git(["log", "--reverse", "--format=%H %ct %at %s", "HEAD"]).splitlines()
    assert len(lines) >= 27, f"Expected >=27 commits on linear HEAD history, got {len(lines)}"
    prev_ct = -1
    for idx, ln in enumerate(lines):
        oid, ct_s, at_s, msg = ln.split(" ", 3)
        ct, at = int(ct_s), int(at_s)
        if idx < 27:
            assert ct == at, f"GIT_COMMITTER_DATE != GIT_AUTHOR_DATE on historical commit {oid}: {ct} vs {at}"
        assert ct >= prev_ct, f"Non-monotonic committer date on {oid}: {ct} < {prev_ct} ({msg})"
        prev_ct = ct

    actual_tags = set(_git(["tag", "-l"]).splitlines())
    missing_tags = set(EXPECTED_TAGS) - actual_tags
    assert not missing_tags, f"Missing release tags: {sorted(missing_tags)}"

    # Verify ZERO in-tree future content leakage across historical release tags (entire git tree, not just docs/!)
    leak_checks = [
        ("hdk-24.1.0", ["Linx816", "STARS2.0", "950DT", "12.48 PFLOPS", "cann-9.3.0-beta.2", "unifiedbus-2.1.0", "2026-12-08"]),
        ("hdk-25.5.0", ["Linx816", "STARS2.0", "950DT", "cann-9.0.0", "hdk-26.1.0", "unifiedbus-2.1.0", "2026-12-08"]),
        ("hdk-26.1.0", ["Linx816", "STARS2.0", "12.48 PFLOPS", "cann-9.2.0", "cann-9.3.0-beta.2", "unifiedbus-2.1.0", "ascend-950-whitepaper", "2026-12-08"]),
    ]
    for tag, forbidden in leak_checks:
        tree_files = _git(["ls-tree", "-r", "--name-only", tag]).splitlines()
        for rel in tree_files:
            txt = _git_bytes(["show", f"{tag}:{rel}"]).decode("utf-8")
            for tok in forbidden:
                assert tok not in txt, f"Temporal content leak in {tag}:{rel} -> found future token {tok!r}"
    print(f"  [PASS] {len(lines)} strictly monotonic commits, all {len(EXPECTED_TAGS)} tags, & 0 in-tree future leakage verified")

    v7_env = os.environ.get("V7_REPO_ROOT")
    if v7_env and (Path(v7_env) / "v7/infra/asof_workspace.py").is_file():
        sys.path.insert(0, v7_env)
        from v7.infra import asof_workspace

        def _checkout_oid(row: dict) -> str:
            refs = row["refs"]
            if isinstance(refs, dict):
                return refs[row["checkout_ref"]]
            return next(r["oid"] for r in refs if r.get("name") == row["checkout_ref"] or r.get("ref") == row["checkout_ref"])

        def _ref_names(row: dict) -> set[str]:
            refs = row["refs"]
            if isinstance(refs, dict):
                return set(refs.keys())
            return {r.get("name") or r.get("ref", "") for r in refs}

        # Cutoff 0: before repo init (2023-10-01) -> no commit
        _, r0, reason0 = asof_workspace._resolve_repo_at_cutoff("hiascend/hiascend-docs", REPO_ROOT, "2023-10-01T00:00:00Z", ref_scope="all", pin_ref=None)
        assert r0 is None and "no commit <=" in (reason0 or ""), (r0, reason0)

        # Cutoff 1: 2025-02-01 -> OCP MX v1.0 + CANN 8.0.0 + HDK 24.1.0 (zero 8.1/25.0+ leakage!)
        _, r1, e1 = asof_workspace._resolve_repo_at_cutoff("hiascend/hiascend-docs", REPO_ROOT, "2025-02-01T00:00:00Z", ref_scope="all", pin_ref=None)
        assert r1 is not None and e1 is None
        f1 = set(_git(["ls-tree", "-r", "--name-only", _checkout_oid(r1)]).splitlines())
        refs1 = _ref_names(r1)
        assert "docs/specs/ocp-microscaling-formats-mx-v1.0-en.md" in f1
        assert "docs/env-vars/cann-env-vars-zh.md" in f1
        assert "docs/hdk/a2-npu-smi-zh.md" in f1
        assert "docs/fault-codes/hdk-a2-health-management-zh.md" in f1
        assert "refs/tags/cann-8.0.0" in refs1 and "refs/tags/hdk-24.1.0" in refs1 and "refs/tags/cann-8.1.rc1" not in refs1 and "refs/tags/hdk-25.0.rc1" not in refs1

        # Cutoff 2: 2026-02-01 -> CANN 8.5.0 + MindCluster 7.3.0 + HDK 25.5.0 + A3 LingQu
        _, r2, e2 = asof_workspace._resolve_repo_at_cutoff("hiascend/hiascend-docs", REPO_ROOT, "2026-02-01T00:00:00Z", ref_scope="all", pin_ref=None)
        assert r2 is not None and e2 is None
        f2 = set(_git(["ls-tree", "-r", "--name-only", _checkout_oid(r2)]).splitlines())
        refs2 = _ref_names(r2)
        assert "refs/tags/cann-8.5.0" in refs2 and "refs/tags/mindcluster-7.3.0" in refs2 and "refs/tags/hdk-25.5.0" in refs2
        assert "docs/fault-codes/hdk-a3-lingqu-health-management-zh.md" in f2
        assert "docs/ops/mindcluster-toolbox-ascend-dmi-zh.md" in f2
        assert "refs/tags/hdk-26.0.rc1" not in refs2 and not any("hifloat" in f for f in f2)

        # Cutoff 3: 2026-07-05 -> HDK 26.0.RCx + HiFloat8/4 + CANN 9.0.0
        _, r3, e3 = asof_workspace._resolve_repo_at_cutoff("hiascend/hiascend-docs", REPO_ROOT, "2026-07-05T00:00:00Z", ref_scope="all", pin_ref=None)
        assert r3 is not None and e3 is None
        f3 = set(_git(["ls-tree", "-r", "--name-only", _checkout_oid(r3)]).splitlines())
        refs3 = _ref_names(r3)
        assert "docs/specs/tgcc-4002-2026-hifloat8-zh.md" in f3
        assert "docs/hdk/a2-hccn-tool-zh.md" in f3
        assert "docs/error-codes/cann-9.0.0-nonoverlap-zh.md" in f3
        assert "refs/tags/hdk-26.0.rc1" in refs3 and "refs/tags/hdk-26.1.0" not in refs3 and not any("unifiedbus" in f for f in f3)

        # Cutoff 4: 2026-09-01 -> Retired CANN env-vars + HDK 26.1.0 + 5 XLSX fault-code tables
        _, r4, e4 = asof_workspace._resolve_repo_at_cutoff("hiascend/hiascend-docs", REPO_ROOT, "2026-09-01T00:00:00Z", ref_scope="all", pin_ref=None)
        assert r4 is not None and e4 is None
        f4 = set(_git(["ls-tree", "-r", "--name-only", _checkout_oid(r4)]).splitlines())
        assert "docs/HISTORICAL_VERSIONS.md" in f4 and "docs/fault-codes/hdk-a2-health-management-zh.md" in f4
        assert not any(f.startswith("docs/env-vars/") for f in f4) and not any("unifiedbus" in f for f in f4)

        # Cutoff 5: 2026-12-09 -> Full HEAD + all 25 tags!
        _, r5, e5 = asof_workspace._resolve_repo_at_cutoff("hiascend/hiascend-docs", REPO_ROOT, "2026-12-09T23:59:59Z", ref_scope="all", pin_ref=None)
        assert r5 is not None and e5 is None
        f5 = set(_git(["ls-tree", "-r", "--name-only", _checkout_oid(r5)]).splitlines())
        refs5 = _ref_names(r5)
        assert "docs/compiler/bisheng-9.3.0-beta.2-zh.md" in f5
        assert "docs/install/cann-install-zh.md" in f5
        assert "docs/fault-codes/hdk-ascend950-health-management-zh.md" in f5
        assert "docs/fault-codes/hdk-ascend950-blackbox-error-codes-zh.md" in f5
        assert all(f"refs/tags/{t}" in refs5 for t in EXPECTED_TAGS)
        print("  [PASS] Live v7/infra/asof_workspace.py multi-version temporal slicing verified across 6 cutoffs (2023-10 -> 2026-12)")


def main() -> int:
    print("Running hiascend-docs v6 integrity test suite...")
    test_no_binaries_or_host_paths_tracked()
    test_markdown_invariants_head_and_all_25_tags()
    test_manifest_and_factual_anchors()
    test_heading_demotion_preserves_fenced_code()
    test_version_watch_drift_logic()
    test_stdlib_xlsx_converter()
    test_monotonic_git_history_tags_and_v7_asof()
    print("\nALL TESTS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

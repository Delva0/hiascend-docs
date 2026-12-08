# `hiascend-docs`

Deterministic, multi-version, `robots.txt`-compliant Git-friendly Markdown mirror of **closed-source Huawei Ascend documentation & open numeric/interconnect standards** needed for `vllm-ascend` engineering and troubleshooting — strictly non-overlapping at `HEAD` with open-source `cann/*` and `Ascend/*` GitCode repositories, zero hash filenames anywhere across `HEAD` and all **25 release tags** (`2023-10-13` → `2026-12-08`).

## Scope & Complete HEAD Layout (`26` Sources, Zero-Hash Semantic Files)

Only permanent closed-source manuals and external standards that are NOT in open-source `cann/*` or `Ascend/*` repos live at `HEAD` (each merged manual includes a full inline `## Table of Contents` at the top of the file):

| Domain | Files under `docs/` | Versions / Coverage | Weekly CI |
|---|---|---|---|
| **All 15 Atlas Hardware SKUs + 950 WP** | `docs/hardware/{ascend950-npu-architecture-whitepaper-zh,atlas-650e-ai-server-zh,atlas-350-accelerator-card-zh,atlas-950-superpod-cluster-zh,atlas-200i-a2-module-zh,atlas-a2-a3-300i-hardware-specs-zh}.md` | Atlas 800T/800I A2, 800I/900 A3 SuperPoD, 300I Duo/A2/Pro, 150, 200I A2, 350, 650E, 850E, 950 SuperPoD + Ascend 950 Whitepaper | Auto HTTP 304 / SHA-256 (5/6); static (1/6) |
| **Open Numeric Formats** | `docs/specs/{ocp-microscaling-formats-mx-v1.0-en,tgcc-4002-2026-hifloat8-zh,tgcc-4002-2026-hifloat8-en,ascend-hifloat8-whitepaper-en,ascend-hifloat4-whitepaper-en}.md` | **OCP MX v1.0** (`MXFP8`/`MXFP4`/`E8M0`), **T/GCC 4002-2026 HiFloat8** (ZH/EN + WP), **HiFloat4** WP | Auto HTTP 304 / SHA-256 |
| **UnifiedBus (灵衢) 2.1.0 Base Spec** | `docs/interconnect/unifiedbus-2.1-zh/` (`_toc.md` + 21 semantic layer/appendix `.md` files) | `UB-Base-Specification-2.1.0` (696 chapters → 21 sections) | Auto HTTP 304 |
| **MindCluster ToolBox (`Ascend-DMI`)** | `docs/ops/mindcluster-toolbox-ascend-dmi-zh.md` | `7.1.RC1` → `7.2.RC1` → `7.3.0` → **`26.2.0`** (141 sections + TOC) | Auto HTTP 304 |
| **HDK A2/A3 CLI, `hccn_tool` & Blackbox (7 generations)** | `docs/hdk/{a2-npu-smi-zh,a3-npu-smi-zh,a2-hccn-tool-zh,a3-hccn-tool-zh,a2-blackbox-log-zh,a3-blackbox-log-zh}.md` | `24.1.0` → `25.0.RC1` → `25.2.0` → `25.3.RC1` → `25.5.0` → `26.0.RCx` → **`26.1.0`** (excl. open DCMI) | Auto HTTP 304 (5/6); local PDF (A2 `hccn_tool`) |
| **HDK Fault-Code Dictionaries (7 `.xlsx`: A2, A3, LingQu & Ascend 950)** | `docs/fault-codes/hdk-{a2,a3}-blackbox-error-codes-zh.md`, `hdk-{a2,a3}-health-management-zh.md`, `hdk-a3-lingqu-health-management-zh.md`, `hdk-ascend950-{blackbox-error-codes,health-management}-zh.md` | Atlas A2 & A3 Blackbox (91+91), Health (143+152), A3 LingQu (6), + **Ascend 950PR&950DT** Blackbox (42) & Health (541) — **1,066** unique hardware fault codes | Local `.xlsx` import + CI version-drift alert |
| **BiSheng Compiler & CANN Install** | `docs/compiler/{bisheng-zh,bisheng-9.3.0-beta.2-zh}.md`, `docs/install/cann-install-zh.md` | CANN `8.0.0` → `9.2.0` → **`9.3.0-beta.2`** | Auto HTTP 304 (9.2 BiSheng); local PDF (9.3-beta.2) |
| **Non-Overlapping CANN Error Codes** | `docs/error-codes/cann-9.0.0-nonoverlap-zh.md` | 76 strictly non-overlapping `EI`/`EZ`/`EC`/`EB`/`EG`/`W*` codes absent from open-source `cann/*` repos (`EZ0008..EZ1014` live in `cann/opbase` & `cann/cannbot-dsl`) | Auto HTTP 304 |

- **Historical Multi-Version Releases (`git tag -l`, 25 tags)**: Complete historical CANN `8.0.0`–`9.1.0` (`env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install`, `release-notes`), **HDK `24.1.0`–`26.1.0` + `hdk-ascend950-25.7.0`**, and MindCluster `7.1.RC1`–`7.3.0` are preserved as strictly monotonic chronological commits and release tags on `main` (see [docs/HISTORICAL_VERSIONS.md](docs/HISTORICAL_VERSIONS.md)). Superseded CANN `env-vars`/`troubleshooting`/`log-ref` docs were cleanly retired on `2026-08-15` after Huawei open-sourced them into `cann/{docs,runtime,ge}/docs`.

## Design Guarantees

- **Zero hash filenames**: Every `.md` file at `HEAD` and across all 25 historical tags has a human-readable, pure-ASCII semantic filename; merged manuals start with a full inline `## Table of Contents`.
- **Zero binaries in git**: Only deterministic UTF-8 LF Markdown and `manifest.json` are tracked; all downloaded official PDFs and `.xlsx` workbooks stay in gitignored `.cache/local-imports/`.
- **100% `robots.txt` compliant CI + Release Drift Notifier**: Weekly GitHub Actions runs `scripts/sync_docs.py --public-only` (15 automated public sources via `HTTP 304` / SHA-256), followed by `scripts/check_upstream_versions.py` which probes the public `llms.txt` release tokens and opens a single deduplicated GitHub Issue whenever Huawei ships a new HDK/CANN version requiring manual `.xlsx`/PDF refresh.
- **Grep-safe formatting**: Pure-ASCII paths, `0` `U+FFFD` glyphs, `0` `U+200B` ZWSP, `0` CRLF, `0` lines > 800 characters, `0` copyright/page-header leaks across `HEAD` and all 25 historical release tags.
- **`v7` `asof_workspace.py` compatible**: Non-shallow linear `main` branch (`27` commits, `25` tags) with strictly monotonic `GIT_AUTHOR_DATE == GIT_COMMITTER_DATE == release_date` and zero in-tree temporal leakage across historical cutoffs (`2025-01` → `2026-12`).

## Usage

```bash
pip install -r requirements.txt
python3 scripts/sync_docs.py --public-only          # Incremental ETag/304 public sync (CI-safe)
python3 scripts/check_upstream_versions.py          # Read-only upstream release token drift probe
python3 tests/test_sync_docs.py                     # Integrity, zero-hash, XLSX, tag & asof tests

# Clone into semantic v7 mirror layout:
git clone https://github.com/Delva0/hiascend-docs.git repos/hiascend/hiascend-docs

# Inspect any historical release without switching branches:
git tag -l
git show cann-8.5.0:docs/env-vars/cann-env-vars-zh.md | head -n 60
git show cann-8.5.0:docs/troubleshooting/cann-troubleshooting-zh.md | head -n 60
git show hdk-24.1.0:docs/hdk/a2-npu-smi-zh.md | head -n 60
git show hdk-25.5.0:docs/fault-codes/hdk-a3-health-management-zh.md
git show mindcluster-7.3.0:docs/ops/mindcluster-toolbox-ascend-dmi-zh.md | head -n 60
```

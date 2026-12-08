# Historical Multi-Version Ascend Documentation Index

This repository tracks multi-version Huawei Ascend documentation as strictly monotonic chronological commits and release tags on `main`.

## Release Tags (`git tag -l`)

| Product | Tag | Release Date | Key Manuals Included at That Tag |
|---|---|---|---|
| **OCP MX** | `ocp-mx-v1.0` | `2023-10-13` | OCP Microscaling Formats v1.0 (`MXFP8`, `MXFP4`, `E8M0`) |
| **CANN** | `cann-8.0.0` | `2025-01-22` | `env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install` |
| **HDK** | `hdk-24.1.0` | `2025-01-23` | Atlas A2 (`24.1.0`) & A3 (`24.1.RC3`) `npu-smi`, `hccn_tool`, `blackbox-log` + 4 `.xlsx` fault tables |
| **CANN** | `cann-8.1.rc1` | `2025-05-26` | `env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `release-notes` |
| **HDK** | `hdk-25.0.rc1` | `2025-05-27` | Atlas A2/A3 `hccn_tool`, `blackbox-log` + 4 `.xlsx` fault tables |
| **MindCluster** | `mindcluster-7.1.rc1` | `2025-07-24` | `ToolBox (Ascend-DMI)`, `release-notes` |
| **CANN** | `cann-8.2.rc1` | `2025-07-28` | `env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install`, `release-notes` |
| **HDK** | `hdk-25.2.0` | `2025-07-29` | Atlas A2/A3 `npu-smi`, `hccn_tool`, `blackbox-log` + 5 `.xlsx` fault tables (adds A3 LingQu) |
| **CANN** | `cann-8.3.rc1` | `2025-11-03` | `env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install`, `release-notes` |
| **MindCluster** | `mindcluster-7.2.rc1` | `2025-11-04` | `ToolBox (Ascend-DMI)`, `release-notes` |
| **HDK** | `hdk-25.3.rc1` | `2025-11-05` | Atlas A2/A3 `npu-smi`, `hccn_tool`, `blackbox-log` + 5 `.xlsx` fault tables (incl. A3 LingQu) |
| **CANN** | `cann-8.5.0` | `2026-01-16` | `env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install`, `release-notes` |
| **MindCluster** | `mindcluster-7.3.0` | `2026-01-19` | `ToolBox (Ascend-DMI)`, `release-notes` |
| **HDK** | `hdk-25.5.0` | `2026-01-20` | Atlas A2/A3 `npu-smi`, `hccn_tool`, `blackbox-log` + 5 `.xlsx` fault tables (incl. A3 LingQu) |
| **CANN** | `cann-9.0.0` | `2026-05-21` | `env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install` |
| **HDK** | `hdk-26.0.rc1` | `2026-06-30` | Atlas A2/A3 `npu-smi`, `hccn_tool`, `blackbox-log` + 5 `.xlsx` fault tables (incl. A3 LingQu) |
| **HiFloat** | `hifloat-2026-07` | `2026-07-01` | HiFloat8 Spec (ZH/EN) & WP, HiFloat4 WP, CANN 9.0 non-overlap error codes |
| **CANN** | `cann-9.1.0` | `2026-07-31` | `env-vars`, `troubleshooting`, `log-ref`, `bisheng`, `install` |
| **HDK** | `hdk-26.1.0` | `2026-08-28` | A2 `hccn_tool` + 5 HDK 26.1.x `.xlsx` fault-code master tables (incl. A3 LingQu) |
| **CANN** | `cann-9.2.0` | `2026-10-13` | `bisheng`, `install` |
| **HDK (Ascend 950)** | `hdk-ascend950-25.7.0` | `2026-11-03` | Ascend 950PR&950DT Blackbox (42 codes) & Health Management (541 codes) fault dictionaries |
| **UnifiedBus** | `unifiedbus-2.1.0` | `2026-11-26` | UnifiedBus (Lingqu) Base Specification 2.1.0 (696 chapters -> 21 sections) |
| **Ascend 950** | `ascend-950-whitepaper` | `2026-11-27` | Ascend 950 NPU Architecture Whitepaper |
| **MindCluster / HDK / Atlas** | `mindcluster-26.2.0` | `2026-12-07` | MindCluster 26.2.0 ToolBox, HDK 26.1.0 CLI, BiSheng 9.2.0, All 15 Atlas SKUs |
| **CANN** | `cann-9.3.0-beta.2` | `2026-12-08` | CANN 9.3.0-beta.2 `install` & `bisheng` |

## Why `docs/env-vars/`, `docs/troubleshooting/`, and `docs/log-ref/` Were Retired on `2026-08-15`

In August 2026, Huawei open-sourced CANN 9.x environment variables, troubleshooting, log reference, and release notes directly into `cann/docs`, `cann/runtime/docs`, `cann/ge/docs`, and `cann/release-management`. To avoid duplicating open-source repos at `HEAD` while preserving complete CANN `8.0.0`-`9.1.0` history:

- **For historical CANN 8.0-9.1 or HDK 24.1-26.0 lookups**, inspect any tag directly with git:
  ```bash
  git tag -l
  git ls-tree -r --name-only cann-8.5.0 docs/
  git show cann-8.2.rc1:docs/env-vars/cann-env-vars-zh.md | head -n 60
  git show cann-8.5.0:docs/troubleshooting/cann-troubleshooting-zh.md | head -n 60
  git show hdk-24.1.0:docs/hdk/a2-npu-smi-zh.md | head -n 60
  git show hdk-25.5.0:docs/fault-codes/hdk-a3-health-management-zh.md
  git show mindcluster-7.3.0:docs/ops/mindcluster-toolbox-ascend-dmi-zh.md | head -n 60
  ```
- Permanently closed-source manuals and external standards remain live in `docs/`.

<div align="center">
  <img src="docs/banner.svg" alt="Agent Skills Archive" width="100%" />
  <br/><br/>
  <a href="#snapshot-statistics"><img alt="Skills" src="https://img.shields.io/badge/Unique%20Skills-2%2C775-0ea5e9?style=for-the-badge" /></a>
  <a href="#snapshot-statistics"><img alt="Names" src="https://img.shields.io/badge/Unique%20Names-2%2C187-818cf8?style=for-the-badge" /></a>
  <a href="#snapshot-statistics"><img alt="Files" src="https://img.shields.io/badge/Files-34%2C440%20(1.04%20GB)-34d399?style=for-the-badge" /></a>
  <a href="#license--author"><img alt="License" src="https://img.shields.io/badge/License-MIT-f59e0b?style=for-the-badge" /></a>
  <p><strong>English</strong> | <a href="START_HERE_FA.md">نسخه فارسی (راهنمای شروع)</a></p>
</div>

---

## Table of Contents

- [Overview](#overview)
- [Snapshot Statistics](#snapshot-statistics)
- [Repository Structure](#repository-structure)
- [Documentation & Catalogs](#documentation--catalogs)
- [Quick Start](#quick-start)
- [Security & Exclusions](#security--exclusions)
- [License & Author](#license--author)

---

## Overview

**Agent Skills Archive** (`2026-12-25`) is a portable, deduplicated snapshot of all AI Agent Skills (`SKILL.md` folders) collected across drives `C:`, `D:`, and `F:` on a Windows workstation.

Each skill folder is normalized, deduplicated by content hash, and indexed into both human-readable Markdown guides and machine-readable CSV/JSON catalogs for easy reuse across AI coding assistants and agentic workflows.

## Snapshot Statistics

| Metric | Count / Size |
| :--- | :--- |
| Found `SKILL.md` instances | **12,012** |
| Unique skill versions | **2,775** |
| Unique skill names | **2,187** |
| Variant versions (`--hash`) | **590** |
| Total files archived | **34,440** (`1.04 GB`) |

## Repository Structure

```text
agent-skills-archive/
├── README.md                  # Main English documentation
├── START_HERE_FA.md           # Persian quick-start guide
├── skills/                    # 2,775 deduplicated skill directories (SKILL.md + scripts/assets)
├── catalog/
│   ├── skills-catalog.csv     # Full spreadsheet catalog of all skills
│   └── COPY_REPORT.json       # Provenance & deduplication report
├── docs/
│   ├── banner.svg             # Repository header banner
│   ├── INSTALL_FA.md          # Per-tool installation guide (Persian)
│   ├── SOURCES_FA.md          # Sources & statistics (Persian)
│   └── CATALOG_FA.md          # Full catalog in Markdown (Persian)
└── _tools/                    # Helper utilities for managing the archive
```

## Documentation & Catalogs

- **Persian Quick Start:** [`START_HERE_FA.md`](START_HERE_FA.md)
- **Install per Tool:** [`docs/INSTALL_FA.md`](docs/INSTALL_FA.md)
- **Sources & Stats:** [`docs/SOURCES_FA.md`](docs/SOURCES_FA.md)
- **Full Markdown Catalog:** [`docs/CATALOG_FA.md`](docs/CATALOG_FA.md)
- **Spreadsheet Catalog:** [`catalog/skills-catalog.csv`](catalog/skills-catalog.csv)
- **Provenance Report:** [`catalog/COPY_REPORT.json`](catalog/COPY_REPORT.json)

## Quick Start

1. **Browse or search** [`catalog/skills-catalog.csv`](catalog/skills-catalog.csv) or [`docs/CATALOG_FA.md`](docs/CATALOG_FA.md) to find a skill.
2. **Copy** the desired folder from `skills/<skill-name>/` into your agent's skills directory (e.g., `~/.gemini/antigravity/skills/`, `~/.claude/skills/`, or `.agent/skills/`).
3. **Review** any bundled scripts inside `scripts/` before executing them.

## Security & Exclusions

- Sensitive files (`.env`, key files, credentials) were automatically excluded during collection.
- `D:\Food` and `D:\Food - Copy` were excluded per workspace policy.
- Always inspect third-party skill scripts before running them in production environments.

## License & Author

- **Author:** [MohammadSadegh Ghasemi](https://github.com/mohammas3983)
- **Snapshot Date:** `2026-12-25`
- **Note:** Individual skills retain their respective upstream licenses where specified.

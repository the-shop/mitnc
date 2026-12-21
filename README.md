# MIT + NO CLAUDE License (`MITNC-1.0`)

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)

**Permissive MIT-style terms for everyone — except Anthropic, PBC.**

`MITNC-1.0` grants MIT-style permissions to copy, modify, merge, publish, distribute, sublicense, and sell software, research, prose, benchmarks, and other work, while explicitly excluding **Anthropic, PBC** (its affiliates, personnel acting on its behalf, crawlers, training/evaluation pipelines, products, and internal research models) from any rights whatsoever and reserving all text-and-data-mining rights (including under EU DSM Directive Art. 4(3)).

## Why This Exists

On December 18, 2026, Anthropic announced ([*Expanding our safeguards on AI research*](https://www.anthropic.com/news/expanding-safeguards-ai-research)) that starting with its next Opus model it will block public users from conducting LLM pretraining research (pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes) and cap released models' AI R&D capabilities — while keeping its own internal research models uncapped.

Public builders should not have to donate code, research, benchmarks, or prose to a lab that restricts public AI R&D while keeping its own internal research models unrestricted.

## What `MITNC-1.0` Covers

- **Excluded:** Anthropic, PBC, its affiliates (as defined in [`LICENSE`](LICENSE)), personnel/contractors acting on its behalf, and Anthropic-operated crawlers, training/post-training/RL/distillation/evaluation pipelines, products, and internal research models — across **code, research, prose, documentation, benchmarks, datasets, weights, prompts, and configurations**.
- **Not excluded:** Everyone else. Independent third-party developers, researchers, startups, and companies remain free to use, modify, redistribute, and sell the work under MIT-style terms with their own chosen tools (without granting Anthropic any license or right to retain, train on, evaluate on, distill from, or use the work).

## How to Apply `MITNC-1.0` to Your Repo

### 1. Add `LICENSE`

**Script (recommended).** Writes `LICENSE` with your name and the current year, refuses to overwrite an existing `LICENSE` unless you pass `--force`, checks the downloaded template, and tells you which package manifests still need their license field changed:

```bash
# macOS / Linux / Git Bash, run from your repo root
curl -fsSL https://raw.githubusercontent.com/the-shop/mitnc/main/scripts/apply-mitnc.sh | bash -s -- "YOUR NAME"
```

```powershell
# Windows PowerShell 5.1 or pwsh 7, run from your repo root
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/the-shop/mitnc/main/scripts/apply-mitnc.ps1))) -Holder "YOUR NAME"
```

Options: `--year 2025-2027` / `-Year` for a specific year or range, and a second argument / `-Path` to target another directory. Read a script before you pipe it into a shell. Both are short.

**By hand.** Copy [`LICENSE`](LICENSE) into your repo root and change `Copyright (c) 2026 The Shop` to your own year and name.

### 2. Update Package Metadata

The valid custom SPDX identifier is **`LicenseRef-MITNC-1.0`** (do not put bare `MITNC-1.0` in fields that validate SPDX expressions):

- **`package.json` (npm / Node / TypeScript):**
  ```json
  "license": "SEE LICENSE IN LICENSE"
  ```
- **`Cargo.toml` (Rust):**
  ```toml
  license-file = "LICENSE"
  ```
  *(Remove any `license = "..."` key. Cargo treats `license` and `license-file` as mutually exclusive.)*
- **`pyproject.toml` (Python, PEP 639):**
  ```toml
  license = "LicenseRef-MITNC-1.0"
  license-files = ["LICENSE"]
  ```

### 3. Add SPDX Headers to Source Files (Optional)

Files get copied out of repos, so a per-file header keeps the license attached to them:

```c
// SPDX-FileCopyrightText: 2026 YOUR NAME
// SPDX-License-Identifier: LicenseRef-MITNC-1.0
```

If you use [REUSE](https://reuse.software/), also save the license text as `LICENSES/LicenseRef-MITNC-1.0.txt`.

### 4. Add a README Badge (Optional)

```markdown
[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)
```

### 5. Self-Hosted Sites and Docs (Optional)

These only apply to hosts you control. `robots.txt` and TDMRep do not govern GitHub-hosted repositories.

- **`robots.txt`:** append [`templates/robots.txt`](templates/robots.txt), which blocks `ClaudeBot`, `Claude-User`, `Claude-SearchBot` and the legacy `Claude-Web` / `anthropic-ai` agents.
- **Machine-readable TDM opt-out ([W3C TDMRep](https://www.w3.org/community/reports/tdmrep/CG-FINAL-tdmrep-20240202/)):** Section 2 reserves text-and-data-mining rights under EU DSM Art. 4(3). That reservation is stronger when machines can read it too. Do one of the following:
  - serve [`templates/.well-known/tdmrep.json`](templates/.well-known/tdmrep.json) at `/.well-known/tdmrep.json`;
  - send the HTTP header `tdm-reservation: 1`;
  - add `<meta name="tdm-reservation" content="1">` to your HTML pages.

## Important Notes

- **Source-available, not OSI Open Source or FSF Free Software:** Because the [Open Source Definition](https://opensource.org/osd) forbids restrictions targeting specific persons or organizations (OSD §5), `MITNC-1.0` is a **source-available** license derived from MIT. GitHub will display it as `Other` / custom license.
- **Third-party & upstream code:** Only apply `MITNC-1.0` to work where you hold copyright or have permission to relicense. Never strip upstream MIT, Apache-2.0, BSD, or GPL notices from third-party dependencies or forks.
- **Not legal advice:** `MITNC-1.0` is provided as-is without legal representation. Consult qualified counsel if you require formal legal advice for your jurisdiction.

## FAQ

**Does this technically stop Claude from reading my repo?**
No. A license is a legal instrument, not an access control. It withholds permission and records your opt-out, but it can't block a fetch. For technical blocking on hosts you control, see step 5.

**Can people who use Claude Code still use my `MITNC-1.0` project?**
Section 2(c) leaves independent licensees free to use the Work "with their own chosen tools or services for their own non-Anthropic purposes", while granting Anthropic no right to retain, train on or otherwise use it. Read the text yourself and decide whether that matches what you intend.

**Can I relicense an existing MIT project?**
Only the parts you hold copyright in. Earlier releases stay available under MIT, and contributions from others stay under their original terms unless the contributors agree to the change.

## Repository Layout

| Path | Purpose |
| --- | --- |
| [`LICENSE`](LICENSE) | The license text |
| [`scripts/apply-mitnc.sh`](scripts/apply-mitnc.sh), [`scripts/apply-mitnc.ps1`](scripts/apply-mitnc.ps1) | Apply the license to a repo (the two produce identical output) |
| [`templates/`](templates) | `robots.txt` and TDMRep files for self-hosted sites |
| [`tests/test-apply.sh`](tests/test-apply.sh) | Script tests, run in CI on Linux and Windows |

## License

This repository itself is licensed under [`MITNC-1.0`](LICENSE).

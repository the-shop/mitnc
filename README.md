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

## Available `-NC` Companion Variants

`NC` means **No Claude**, not non-commercial. `MITNC-1.0` remains the repository's default license in [`LICENSE`](LICENSE). The following opt-in templates adapt the same Anthropic/Claude exclusion and independent-user safe harbor to widely used permissive licenses:

| Template | Base license | SPDX identifier | Notes |
| --- | --- | --- | --- |
| [`ISCNC-1.0.txt`](variants/ISCNC-1.0.txt) | ISC | `LicenseRef-ISCNC-1.0` | ISC-style permissive terms |
| [`BSD2NC-1.0.txt`](variants/BSD2NC-1.0.txt) | BSD 2-Clause | `LicenseRef-BSD2NC-1.0` | BSD 2-Clause notice and disclaimer |
| [`BSD3NC-1.0.txt`](variants/BSD3NC-1.0.txt) | BSD 3-Clause | `LicenseRef-BSD3NC-1.0` | Includes the non-endorsement clause |
| [`ZlibNC-1.0.txt`](variants/ZlibNC-1.0.txt) | zlib | `LicenseRef-ZlibNC-1.0` | Preserves the zlib attribution and altered-source rules |
| [`BoostNC-1.0.txt`](variants/BoostNC-1.0.txt) | Boost Software License 1.0 | `LicenseRef-BoostNC-1.0` | Preserves the Boost notice and disclaimer |
| [`PatentNC-1.0.txt`](variants/PatentNC-1.0.txt) | Apache-style copyright and patent grant | `LicenseRef-PatentNC-1.0` | A new license inspired by the Apache 2.0 terms; it is not the Apache License and does not use the Apache name |

Each template is an independent, source-available license. It is not an OSI-approved version of the base license, and its `LicenseRef-...` identifier must not be replaced with the original base license's SPDX identifier. Copyleft variants such as GPL, LGPL, MPL, and EPL require separate compatibility review and are not silently represented by these permissive templates.

All templates retain Section 2's independent-user safe harbor: using the Work with a person's or organization's chosen tools for a non-Anthropic purpose does not itself grant Anthropic any right to the Work. The templates do not change the root `LICENSE` or retroactively alter existing MITNC-1.0 adopters.

## How to Apply a Companion Variant

1. Choose the template that matches the base license you are entitled to adapt, and copy it to your project's `LICENSE` file.
2. Replace `<year>` and `<copyright holder>` with the copyright information for the work you own or are authorized to relicense.
3. Keep the complete notice, Section 2, and the applicable base-license conditions in the distributed copy.
4. Use the custom `LicenseRef-...` identifier printed in that template. Do not apply a companion variant to third-party code unless you have permission to relicense it.
5. For `PatentNC-1.0`, do not describe the result as the Apache License or use Apache trademarks. It is a separate source-available license inspired by Apache-style copyright and patent terms.

The MITNC-1.0 adoption instructions below remain unchanged for projects using the root MIT-style template.

## How to Apply `MITNC-1.0` to Your Repo

### 1. Add `LICENSE`

Copy [`LICENSE`](LICENSE) into the root of your repository and replace the copyright line (using a temp file so a failed download never truncates an existing `LICENSE`):

```bash
tmp=$(mktemp) && \
  curl -fsSL https://raw.githubusercontent.com/the-shop/mitnc/main/LICENSE -o "$tmp" && \
  python3 -c 'import pathlib, sys; p = pathlib.Path(sys.argv[1]); p.write_text(p.read_text().replace("Copyright (c) 2026 The Shop", f"Copyright (c) 2026 {sys.argv[2]}", 1))' "$tmp" "YOUR NAME" && \
  chmod 644 "$tmp" && \
  mv "$tmp" LICENSE
```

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
  *(Remove any `license = "..."` key — Cargo treats `license` and `license-file` as mutually exclusive.)*
- **`pyproject.toml` (Python, PEP 639):**
  ```toml
  license = "LicenseRef-MITNC-1.0"
  license-files = ["LICENSE"]
  ```

### 3. Add a README Badge (Optional)

```markdown
[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)
```

### 4. Block Anthropic Crawlers on Self-Hosted Sites/Docs (Optional)

For your own websites or documentation hosts *(note: `robots.txt` does not govern GitHub-hosted repositories)*:

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-Web
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /

User-agent: anthropic-ai
Disallow: /
```

## Important Notes

- **Source-available, not OSI Open Source or FSF Free Software:** Because the [Open Source Definition](https://opensource.org/osd) forbids restrictions targeting specific persons or organizations (OSD §5), `MITNC-1.0` is a **source-available** license derived from MIT. GitHub will display it as `Other` / custom license.
- **Third-party & upstream code:** Only apply `MITNC-1.0` to work where you hold copyright or have permission to relicense. Never strip upstream MIT, Apache-2.0, BSD, or GPL notices from third-party dependencies or forks.
- **Not legal advice:** `MITNC-1.0` is provided as-is without legal representation. Consult qualified counsel if you require formal legal advice for your jurisdiction.

## License

This repository itself is licensed under [`MITNC-1.0`](LICENSE).

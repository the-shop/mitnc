# MIT + NO CLAUDE License (`MITNC-1.1`)

[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](LICENSE)

**MIT-style permissions for independent work, subject to the exclusions in Section 2.**

[`MITNC-1.1`](LICENSE) lets you use, copy, modify, merge, publish, distribute, sublicense, and sell the work, subject to Sections 1 and 2. It covers software, research, prose, documentation, benchmarks, datasets, weights, configurations, and associated files.

## Why This Exists

On December 18, 2026, Anthropic announced ([*Expanding our safeguards on AI research*](https://www.anthropic.com/news/expanding-safeguards-ai-research)) that starting with its next Opus model it will block public users from conducting LLM pretraining research (pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes) and cap released models' AI R&D capabilities — while keeping its own internal research models uncapped.

Public builders should not have to donate code, research, benchmarks, or prose to a lab that restricts public AI R&D while keeping its own internal research models unrestricted.

## Who Is Excluded?

Section 2(a) always excludes **Anthropic, PBC**, its successors and assigns, and entities that meet the license's control test. Personnel, contractors, and agents are excluded when acting for Anthropic or at its direction. Anthropic's systems, including Claude and Claude Code, are excluded to the extent they operate for its benefit.

Section 2(a)(iv) excludes participants only for their role in the following activities. This includes intermediaries and subcontractors at every tier.

| Activity | Example |
| --- | --- |
| Work Anthropic commissions, directs, or procures for itself | A subcontractor runs a benchmark for Anthropic and returns only scores. |
| Project-specific support | Anthropic earmarks compute credits for an independent safety evaluation. |
| Joint development or commercialization | A company and Anthropic build or market a service together. |
| Hosting, resale, and other activities under Anthropic's partner, reseller, or provider agreements | A cloud provider hosts Claude under contract with Anthropic. |

Partner status, investment, general program benefits or credits, and ordinary product or API use alone do not trigger this exclusion. A partner can use the work on an unrelated client project if it follows the license.

### What if Anthropic receives only the results?

Suppose Anthropic gives a partner money or compute credits for a specific evaluation. The partner runs MITNC-licensed code on its own machines and sends Anthropic only the scores. **MITNC-1.1 does not permit that use.** Because Anthropic earmarked support for the project, Section 2(a)(iv)(B) excludes the partner from using the code for that evaluation, even if the partner chose the methods.

Section 2(c)(ii) also bars licensees from knowingly running the code on Anthropic's behalf or helping others do so. This rule applies even without funding and even if the scores contain no Covered Material.

## Using and Sharing the Work

**Covered Material** includes the work and any derivative works, trained weights, datasets, or benchmarks derived from it. Section 2(b) reserves all rights, including copyright and patent rights, against excluded parties and opts out of text and data mining by them.

- **Redistribution.** Include the copyright and permission notices and Section 2 in all copies or substantial portions of the work. Keep every redistribution and sublicense subject to Section 2.
- **Public hosting.** You may publish Covered Material on a public site or repository. Do not sell, sublicense, transfer, or knowingly provide it to an excluded party, even indirectly. Do not knowingly perform, arrange, procure, or facilitate its use on an excluded party's behalf.
- **Tool choice.** Independent users may choose tools for themselves or clients. Knowingly submitting Covered Material to an excluded party for processing violates Section 2(c) even if the service retains nothing.
- **Termination.** A Section 2 breach automatically ends your rights. Compliant downstream recipients keep theirs. Licensees other than Anthropic regain permitted rights by curing an unintentional breach within 30 days of written notice.

## How to Apply `MITNC-1.1` to Your Repo

### 1. Add `LICENSE`

Copy [`LICENSE`](LICENSE) from this revision into your repository root and replace the copyright line with your own year and name.

Alternatively, replace `YOUR NAME` below and run the command from your repository root. It replaces an existing `LICENSE` only if upstream `main` supplies `MITNC-1.1`.

```bash
(
  set -eu
  tmp=$(mktemp ./LICENSE.XXXXXX)
  trap 'rm -f "$tmp"' EXIT
  curl -fsSL https://raw.githubusercontent.com/the-shop/mitnc/main/LICENSE -o "$tmp"
  grep -Fxq 'SPDX-License-Identifier: LicenseRef-MITNC-1.1' "$tmp" || {
    echo "Expected MITNC-1.1. Copy LICENSE from this revision instead." >&2
    exit 1
  }
  python3 -c 'import pathlib, sys; p = pathlib.Path(sys.argv[1]); p.write_text(p.read_text().replace("Copyright (c) 2026 The Shop", f"Copyright (c) 2026 {sys.argv[2]}", 1))' "$tmp" "YOUR NAME"
  chmod 644 "$tmp"
  mv "$tmp" LICENSE
)
```

### 2. Update Package Metadata

Use **`LicenseRef-MITNC-1.1`** in fields that accept custom SPDX license references.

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
  license = "LicenseRef-MITNC-1.1"
  license-files = ["LICENSE"]
  ```

### 3. Add a README Badge (Optional)

```markdown
[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](LICENSE)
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

- **Source availability.** `MITNC-1.1` is a source-available license derived from MIT. Its exclusion of specific parties conflicts with [Section 5 of the Open Source Definition](https://opensource.org/osd).
- **Third-party code.** Apply `MITNC-1.1` only to work you own or have permission to relicense. Preserve upstream license notices in dependencies and forks.
- **Legal advice.** This summary is for information only. Consult qualified counsel for advice in your jurisdiction.

## License

This repository itself is licensed under [`MITNC-1.1`](LICENSE).

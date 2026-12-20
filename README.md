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

## Strict Variant (`MITNC-Strict-1.0`)

For maintainers who also want to bar using the Work with **Claude Code**, **Claude models**, **Anthropic APIs** (including via third-party cloud/IDE routers), and **Anthropic-sponsored or proxy evaluations**, this repository provides [`MITNC-Strict-1.0.txt`](MITNC-Strict-1.0.txt) (`LicenseRef-MITNC-Strict-1.0`) alongside `MITNC-1.0` without changing existing `MITNC-1.0` terms.

| Feature | `MITNC-1.0` ([`LICENSE`](LICENSE)) | `MITNC-Strict-1.0` ([`MITNC-Strict-1.0.txt`](MITNC-Strict-1.0.txt)) |
| --- | --- | --- |
| Excludes Anthropic, PBC, affiliates, personnel, & Anthropic pipelines | Yes | Yes |
| Excludes independent users processing the Work with Claude Code / Claude models | No | Yes (work-scoped; unrelated works stay allowed) |
| Covers Claude via Bedrock, Vertex AI, Azure, Copilot, Cursor, Windsurf, OpenRouter | No | Yes (when knowingly used or configured; protects against silent provider forwarding) |
| Closes ZDR / Enterprise / commercial-plan exemptions | Partial | Yes (explicit) |
| Bars distribution of modifications generated from Covered Material using Prohibited Tooling | No | Yes |
| Covers earmarked Anthropic funding, multi-tier subcontractors, & results-only evaluations | Partial | Yes (explicit) |
| Mandatory exclusion flow-down on derivatives, binaries, datasets, & weights | Yes (Section 2) | Yes (Sections 1–4) |

**Covered Material** includes the Work and derivative works, compiled binaries, datasets, benchmarks, and model weights (including fine-tuned, distilled, quantized, or adapter weights) derived directly or indirectly from it. You may use Anthropic products on unrelated work, and independent third-party implementations of open protocols or specifications remain allowed when not connecting to Anthropic models or services.

**When processing goes wrong (§3(b)).** Act when you discover the facts or receive written notice from the copyright holder, whichever comes first. Stop deliberate prohibited actions immediately. Stop affected automation as soon as reasonably practicable. The 30 days are for remediation. Finishing cleanup on time does not excuse continued knowing use.

- **Silent forwarding.** Disable the route or stop sending Covered Material to the provider. Stop using and distributing affected outputs. Within 30 days, delete incident-related copies, contexts, and outputs under your control and request third-party deletion where feasible.
- **Unknowingly received contributions.** Stop distributing affected versions. Use them only to remove or replace the prohibited contribution. Within 30 days, fix the affected versions or delete and discontinue them. You may continue using and distributing unaffected or corrected versions.
- **Missing notices only.** For a first, unintentional omission, restore the required notices within 30 days to regain rights for future compliant use. You may keep otherwise compliant material.

### How to Apply `MITNC-Strict-1.0`

1. **Copy the template:** Copy [`MITNC-Strict-1.0.txt`](MITNC-Strict-1.0.txt) to `LICENSE` in your repository root and fill in or add your copyright notice line(s) (`<YEAR>` and `<COPYRIGHT HOLDER>`). *(If fetching remotely, pin to a specific commit SHA and verify its SHA-256 hash rather than overwriting `LICENSE` from an unpinned `main` URL.)*
2. **Package metadata:** Use `license = "LicenseRef-MITNC-Strict-1.0"` and `license-files = ["LICENSE"]` in `pyproject.toml` (PEP 639; requires modern backends such as `setuptools >= 77.0.3`), `"license": "SEE LICENSE IN LICENSE"` in `package.json`, or `license-file = "LICENSE"` in `Cargo.toml`.
3. **Optional technical guardrails:** Pair `robots.txt` with `TDM-Reservation: 1` (or `/.well-known/tdmrep.json`) on self-hosted sites for machine-readable EU DSM Art. 4(3) signals, and optionally reject PRs/commits with Anthropic trailers (for example `noreply@anthropic\.com` or `Co-Authored-By:.*Anthropic`, noting trailer checks do not catch unattributed edits).
4. **Template reuse:** The [standalone template permission](#standalone-template-permission) below lets you adopt the strict template without including this repository's `LICENSE`. Modified template texts fall under this repository's [`MITNC-1.0`](LICENSE) license (not the standalone template permission) and should use a different license name and SPDX identifier to avoid misrepresenting modified terms.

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

- **Source-available, not OSI Open Source or FSF Free Software:** Because the [Open Source Definition](https://opensource.org/osd) prohibits discrimination against persons or groups (§5), `MITNC-1.0` and `MITNC-Strict-1.0` are **source-available** licenses modeled on MIT. GitHub will display them as `Other` / custom license.
- **Copyleft compatibility:** The additional restrictions in both licenses may conflict with copyleft terms. Check the licenses of your dependencies and the conditions for distributing the combined work.
- **Platform Terms of Service:** Hosting a public repository on GitHub (or another forge) grants that platform the rights specified in its Terms of Service regardless of your `LICENSE` file.
- **Third-party & upstream code:** Only apply `MITNC-1.0` or `MITNC-Strict-1.0` to work where you hold copyright or have permission to relicense. Never strip upstream MIT, Apache-2.0, BSD, or GPL notices from third-party dependencies or forks.
- **Not legal advice:** `MITNC-1.0` and `MITNC-Strict-1.0` are provided as-is without legal representation. Consult qualified counsel if you require formal legal advice for your jurisdiction.

## License

This repository itself is licensed under [`MITNC-1.0`](LICENSE).

### Standalone template permission

The copyright holders of [`MITNC-Strict-1.0.txt`](MITNC-Strict-1.0.txt) separately grant anyone who is not an Excluded Party under [`MITNC-1.0`](LICENSE) permission to copy and redistribute [`MITNC-Strict-1.0.txt`](MITNC-Strict-1.0.txt) as a standalone license for a project, unchanged except for filling in, updating, or adding copyright notice line(s) (`<YEAR>` and `<COPYRIGHT HOLDER>`). For that use alone, the notice and flow-down requirements of `MITNC-1.0` §1 do not apply. This permission covers only the verbatim template; modified texts remain governed by [`LICENSE`](LICENSE) and should not reuse `MITNC-Strict-1.0` or `LicenseRef-MITNC-Strict-1.0` so modified terms are not misrepresented. This permission does not alter the terms of `MITNC-Strict-1.0` for any project that adopts it.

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

Copy [`LICENSE`](LICENSE) into the root of your repository. The template includes a non-binding automated-agent notice; replace the copyright holder and set `OWNER/REPO` to your GitHub `owner/repo` (using a temp file so a failed download never truncates an existing `LICENSE`):

```bash
tmp=$(mktemp) && \
  curl -fsSL https://raw.githubusercontent.com/the-shop/mitnc/main/LICENSE -o "$tmp" && \
  python3 -c 'import pathlib, sys; p = pathlib.Path(sys.argv[1]); p.write_text(p.read_text().replace("Copyright (c) 2026 The Shop", f"Copyright (c) 2026 {sys.argv[2]}", 1).replace("OWNER/REPO", sys.argv[3]))' "$tmp" "YOUR NAME" "OWNER/REPO" && \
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

### 5. Access Detection and Enforcement Record (Optional)

MITNC-1.0 does not allow Anthropic (an Excluded Party) to access, copy, crawl, or otherwise use the Work. Section 2(b) reserves all rights against Anthropic for those uses. A prohibition is difficult to enforce without a record that access occurred. After you replace `OWNER/REPO`, the non-binding notice in [`LICENSE`](LICENSE) points automated agents at https://no-claude.com/verify?repo=OWNER/REPO, producing a timestamped request record when clients fetch that repo-tagged URL. A hit classified `Anthropic IP verified`—the source IP matched Anthropic's official crawler ranges—is the access signal an owner would need to investigate or pursue enforcement. [no-claude.com](https://no-claude.com) is an independent hosted Apache 2.0-NC project crediting `MITNC-1.0`. The notice is optional, non-binding, creates no new obligation, and does not change the license terms.

For additional page-load requests, you can optionally add a 1×1 pixel whose URL includes `surface=readme`:

```html
<img src="https://no-claude.com/pixel.gif?repo=OWNER/REPO&surface=readme" width="1" height="1" alt="">
```

Public per-repo access counts: https://no-claude.com/access?repo=OWNER/REPO (human page) and https://no-claude.com/api/access?repo=OWNER/REPO (JSON). Only aggregate counts are public—no raw IP addresses or user agents—and API responses are cached up to 60 seconds.

- **Evidence and limits:** `/verify` and the optional pixel record only requests reaching no-claude.com with the self-declared `repo=` tag; they do not observe GitHub views or clones. `Anthropic IP verified` means the source IP matched Anthropic's official published crawler IPv4 ranges ([feed](https://claude.com/crawling/bots.json), cached at most 1 hour). It is evidence of a request from that range—not proof of Anthropic identity, copying, training, or legally sufficient access. IPv6 sources are never IP-verified; user agents can be spoofed; `GitHub Camo` can obscure the original viewer. Absence of hits does not mean there was no repository access.
- **Data and retention:** Raw per-request logs (timestamp, IP, ASN, user agent, referer, method, internal row id, etc.) are stored privately by no-claude.com in Cloudflare R2 for access/bot analysis; aggregate counts are kept in Cloudflare D1. The admin dashboard is gated. Logging is best-effort. Past rows remain unless the operator deletes them; there is no automatic retention or purge.
- **Opt-out:** To stop future requests from your copy, remove the non-binding notice and omit the optional pixel. Leaving `OWNER/REPO` unreplaced is not an opt-out: requests can still be logged under the placeholder. Past rows remain unless the operator deletes them.

## Important Notes

- **Source-available, not OSI Open Source or FSF Free Software:** Because the [Open Source Definition](https://opensource.org/osd) forbids restrictions targeting specific persons or organizations (OSD §5), `MITNC-1.0` is a **source-available** license derived from MIT. GitHub will display it as `Other` / custom license.
- **Third-party & upstream code:** Only apply `MITNC-1.0` to work where you hold copyright or have permission to relicense. Never strip upstream MIT, Apache-2.0, BSD, or GPL notices from third-party dependencies or forks.
- **Not legal advice:** `MITNC-1.0` is provided as-is without legal representation. Consult qualified counsel if you require formal legal advice for your jurisdiction.

## License

This repository itself is licensed under [`MITNC-1.0`](LICENSE).

Created by [@lotar_vk](https://x.com/lotar_vk).

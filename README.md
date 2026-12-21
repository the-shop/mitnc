# MIT + NO AI Training License (`MITNAI-1.0`)

**Permissive MIT-style terms for everyone — except for any use in artificial intelligence or machine learning training pipelines.**

`MITNAI-1.0` grants MIT-style permissions to copy, modify, merge, publish, distribute, sublicense, and sell software, research, prose, benchmarks, and other work, while explicitly reserving all rights against **any use of this work for artificial intelligence, machine learning, large language model, generative model, vision model, or embedding model training purposes whatsoever** and reserving all text-and-data-mining rights (including under EU DSM Directive Art. 4(3)).

## Why This Exists

Many authors, researchers and developers do not wish to donate their code, writing, datasets, benchmarks and documentation to be consumed as raw training material for AI systems of any provider. Existing permissive licenses such as MIT do not distinguish between normal human and application use versus automated model training, distillation, embedding extraction and model evaluation.

Public builders should retain the choice to share their work freely for people and regular software development, while withholding permission for their work to be fed into AI training pipelines.

## What `MITNAI-1.0` Covers

- **Excluded use:** Any use of this work for pre-training, continued training, fine-tuning, reinforcement learning, distillation, embedding generation, synthetic data extraction, model benchmarking for training selection, or automated scraping whose primary purpose is supplying training data for AI/ML models. This applies to code, research, prose, documentation, benchmarks, datasets, weights, prompts, and configurations, regardless of the operator, company, or model name.
- **Not excluded:** Everyone else and all ordinary use. Independent third-party developers, researchers, startups, and companies remain free to use, modify, redistribute, and sell the work under MIT-style terms for regular software development, human reading, manual testing, static analysis, application integration, and normal evaluation that is not part of an AI training pipeline. No permission is granted for training-related consumption.

## How to Apply `MITNAI-1.0` to Your Repo

### 1. Add `LICENSE`

Copy the `LICENSE` text into the root of your repository and replace the copyright line (using a temp file so a failed download never truncates an existing `LICENSE`):

```
tmp=$(mktemp) && \
  curl -fsSL https://raw.githubusercontent.com/your-username/mitnai/main/LICENSE -o "$tmp" && \
  python3 -c 'import pathlib, sys; p = pathlib.Path(sys.argv[1]); p.write_text(p.read_text().replace("Copyright (c) 2026 MITNAI Contributors", f"Copyright (c) 2026 {sys.argv[2]}", 1))' "$tmp" "YOUR NAME" && \
  chmod 644 "$tmp" && \
  mv "$tmp" LICENSE
```

### 2. Update Package Metadata

The valid custom SPDX identifier is **`LicenseRef-MITNAI-1.0`** (do not put bare `MITNAI-1.0` in fields that validate SPDX expressions):

- **`package.json` (npm / Node / TypeScript):**
```
"license": "SEE LICENSE IN LICENSE"
```
- **`Cargo.toml` (Rust):**
```
license-file = "LICENSE"
```

*(Remove any `license = "..."` key — Cargo treats `license` and `license-file` as mutually exclusive.)*
- **`pyproject.toml` (Python, PEP 639):**
```
license = "LicenseRef-MITNAI-1.0"
license-files = ["LICENSE"]
```

### 3. Add a README Badge (Optional)

```
[![License: MITNAI-1.0](https://img.shields.io/badge/License-MITNAI--1.0-orange.svg)](https://github.com/your-username/mitnai/blob/main/LICENSE)
```

### 4. Block AI Crawlers on Self-Hosted Sites/Docs (Optional)

For your own websites or documentation hosts *(note: `robots.txt` does not govern GitHub-hosted repositories)*:

```
User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: CCBot
Disallow: /

User-agent: PerplexityBot
Disallow: /

User-agent: AmazonBot
Disallow: /

User-agent: Bytespider
Disallow: /
```

## Important Notes

- **Source-available, not OSI Open Source or FSF Free Software:** Because the [Open Source Definition](https://opensource.org/osd) forbids restrictions limiting fields of endeavor, `MITNAI-1.0` is a **source-available** license derived from MIT. GitHub will display it as `Other` / custom license.
- **Third-party & upstream code:** Only apply `MITNAI-1.0` to work where you hold copyright or have permission to relicense. Never strip upstream MIT, Apache-2.0, BSD, or GPL notices from third-party dependencies or forks.
- **Not legal advice:** `MITNAI-1.0` is provided as-is without legal representation. Consult qualified counsel if you require formal legal advice for your jurisdiction.

## License

This repository itself is licensed under [`MITNAI-1.0`](LICENSE).

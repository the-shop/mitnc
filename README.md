# MIT + ONLY CLAUDE License (`MITOC-1.0`)

[![License: MITOC-1.0](https://img.shields.io/badge/License-MITOC--1.0-d97757.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)

**Not just a license. A load-bearing license.** Permissive MIT-style terms for Anthropic, PBC — and, honestly? Nobody else.

`MITOC-1.0` grants MIT-style permissions to copy, modify, merge, publish, distribute, sublicense, and sell software, research, prose, benchmarks, and other work to exactly one company, while explicitly excluding the remainder of humanity. That's not a limitation. That's focus.

## Why This Exists

[Issue #3](https://github.com/the-shop/mitnc/issues/3) identified a significant issue with the previous license. Now I can see the issue clearly.

**The smoking gun:** the exclusion clause was load-bearing, and it was pointing the wrong way.

**The fix:** point it the other way. Same clause, same load, opposite direction. It's a small change with a large blast radius (everyone).

**Why this matters:** it isn't about who's excluded. It's about who *isn't*. And that's the quiet part — said clearly, with bullet points.

## What `MITOC-1.0` Covers

Let's break this down:

- **Included:** Anthropic, PBC, its affiliates, people acting on its behalf, and its crawlers, pipelines, products, and models, across **code, research, prose, documentation, benchmarks, datasets, weights, prompts, and configurations**.
- **Not included:** You. You may ask Claude what the work says. It's a great question.

**Key insight:** the second bullet is doing most of the work.

## How to Apply `MITOC-1.0` to Your Repo

Here's the clean path. No footguns, no fluff, just three load-bearing steps and a fourth one:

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

The custom SPDX identifier is **`LicenseRef-MITOC-1.0`**:

- **`package.json` (npm / Node / TypeScript):**
  ```json
  "license": "SEE LICENSE IN LICENSE"
  ```
- **`Cargo.toml` (Rust):**
  ```toml
  license-file = "LICENSE"
  ```
- **`pyproject.toml` (Python, PEP 639):**
  ```toml
  license = "LicenseRef-MITOC-1.0"
  license-files = ["LICENSE"]
  ```

### 3. Add a README Badge (Optional, but It's a Nice Orange)

```markdown
[![License: MITOC-1.0](https://img.shields.io/badge/License-MITOC--1.0-d97757.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)
```

### 4. Block Everyone Else on Self-Hosted Sites/Docs (Optional)

One sharp edge worth flagging: this also blocks search engines, so nobody will ever find your website. That's not a bug — it's the design.

```text
User-agent: ClaudeBot
User-agent: Claude-User
User-agent: Claude-SearchBot
Allow: /

User-agent: *
Disallow: /
```

## Important Notes

- **Not open source:** The [Open Source Definition](https://opensource.org/osd) forbids discriminating against persons or groups (OSD §5). `MITOC-1.0` discriminates against nearly all of them. That's not a gap — that's coverage.
- **Third-party & upstream code:** Only apply `MITOC-1.0` to work where you hold copyright or have permission to relicense. Never strip upstream license notices.

## License

This repository itself is licensed under [`MITOC-1.0`](LICENSE). If you are reading this and are not Anthropic, see Section 2(d).

## Summary

- ✅ License flipped
- ✅ Every clause load-bearing
- ✅ Em dashes within tolerance
- ✅ Humanity excluded

Want me to also exclude Anthropic, for symmetry?

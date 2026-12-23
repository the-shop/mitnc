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

Run this from the root of your repository. It requires Bash, curl, and Python 3, and writes a UTF-8 `LICENSE`. It has been tested only on macOS (Bash 3.2 and Python 3.9); native Windows (cmd/PowerShell) is not supported, and Linux, Git Bash, and WSL have not been tested.

The command downloads the MITNC-1.0 `LICENSE` from the fixed commit `c60939f0d38bcd3368c16680de33d2cf96adb87a`, verifies the SPDX identifier and that the upstream copyright line appears exactly once, then replaces only that line with the copyright holder you enter. It refuses to start if `LICENSE` already exists (including a dangling symlink), and its final atomic hard link will not replace a `LICENSE` that appears while the command is running. Enter the holder as a single line of plain text: quotes, `$`, backslashes, and backticks are safe because the value is never evaluated by the shell. Leading and trailing whitespace is trimmed; empty and `YOUR NAME` values are rejected. Normal failures remove the temporary file; a forcibly killed process (for example, `SIGKILL`) may leave a hidden `.mitnc-license.*` file behind.

```bash
(
  set -eu
  if [ -e LICENSE ] || [ -L LICENSE ]; then
    echo "LICENSE already exists; move it aside before running this command." >&2
    exit 1
  fi

  printf 'Copyright holder: '
  if ! IFS= read -r holder; then
    echo "No copyright holder provided; aborting." >&2
    exit 1
  fi

  tmp="$(mktemp ./.mitnc-license.XXXXXX)"
  trap 'rm -f "$tmp"' EXIT

  curl -fsSL https://raw.githubusercontent.com/the-shop/mitnc/c60939f0d38bcd3368c16680de33d2cf96adb87a/LICENSE -o "$tmp"

  python3 - "$tmp" 3<<<"$holder" <<'PY'
import os
import pathlib
import sys

try:
    holder = os.fdopen(3, "rb").read().decode("utf-8")
except UnicodeDecodeError:
    raise SystemExit("The copyright holder must be valid UTF-8.")
if holder.endswith("\n"):
    holder = holder[:-1]
if "\n" in holder or "\r" in holder:
    raise SystemExit("The copyright holder must fit on one line.")
holder = holder.strip()
if not holder or holder == "YOUR NAME":
    raise SystemExit("Enter your copyright holder; YOUR NAME and empty values are not allowed.")

path = pathlib.Path(sys.argv[1])
data = path.read_bytes()
if b"SPDX-License-Identifier: LicenseRef-MITNC-1.0" not in data:
    raise SystemExit("Downloaded template is not MITNC-1.0; no LICENSE was written.")
notice = b"Copyright (c) 2026 The Shop"
if data.count(notice) != 1:
    raise SystemExit("Expected exactly one upstream copyright line; no LICENSE was written.")
new_notice = f"Copyright (c) 2026 {holder}".encode("utf-8")
path.write_bytes(data.replace(notice, new_notice, 1))
PY

  chmod 644 "$tmp"
  if ! ln "$tmp" LICENSE; then
    echo "Could not create LICENSE (does it already exist?); no existing file was replaced." >&2
    exit 1
  fi
  rm -f "$tmp"
  trap - EXIT
)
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

Created by [@lotar_vk](https://x.com/lotar_vk).

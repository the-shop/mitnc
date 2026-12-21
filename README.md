# MIT + NO CLAUDE License (`MITNC-1.1`)

[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](LICENSE)

**MIT-style permissive terms for everyone — except Anthropic, PBC.**

`MITNC-1.1` grants MIT-style permissions to copy, modify, merge, publish, distribute, sublicense, and sell software, research, prose, benchmarks, datasets, weights, prompts, configurations, and other work, while excluding **Anthropic, PBC** and its affiliates, personnel acting on its behalf, and Anthropic-operated systems and pipelines from any rights except the narrow, strictly limited user-directed processing rule in Section 5. It also reserves text-and-data-mining rights (including under EU DSM Directive Art. 4(3)) and provides an explicit patent and database-rights grant for permitted licensees.

> **Version 1.1** fixes the ambiguities and enforcement gaps identified in the issue tracker and pull requests. See [`CHANGELOG.md`](CHANGELOG.md) for the full 1.0 → 1.1 changes and the proposals that were considered but not adopted.

## Why This Exists

On December 18, 2026, Anthropic announced ([*Expanding our safeguards on AI research*](https://www.anthropic.com/news/expanding-safeguards-ai-research)) that starting with its next Opus model it will block public users from conducting LLM pretraining research (pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes) and cap released models' AI R&D capabilities — while keeping its own internal research models uncapped.

Public builders should not have to donate code, research, benchmarks, or prose to a lab that restricts public AI R&D while keeping its own internal research models unrestricted.

## What `MITNC-1.1` Covers

- **Excluded Parties:** Anthropic, PBC; its affiliates (more than 50% voting control or direct power to direct management or policies); personnel, contractors, subcontractors, and agents acting for or on its behalf; and conduits or intermediaries knowingly helping provide the Work to them.
- **Excluded Systems:** Anthropic-operated crawlers, training/post-training/RL/distillation/evaluation pipelines, products, services, and internal research models — including Claude, Claude Code, ClaudeBot, Claude-Web, Claude-User, Claude-SearchBot, anthropic-ai, and any successor or renamed model.
- **Covered material:** code, research, prose, documentation, benchmarks, datasets, weights, prompts, and configurations.
- **Anthropic-Supported Activity:** no licensee may knowingly use the Work in a project, evaluation, benchmark, research activity, or deliverable that is specifically funded, commissioned, sponsored, directed, or resourced by Anthropic or its affiliates, including through intermediaries. General untied investment or credits alone do not trigger this rule.
- **Not excluded:** Everyone else. Independent developers, researchers, startups, and companies remain free to use, modify, redistribute, and sell the Work under MIT-style terms.

### Independent users and user-directed processing

Section 5 resolves the 1.0 conflict between the exclusion of Claude/Claude Code systems and the permission for independent users to use tools of their choice:

- An independent licensee may use a tool or service of its choice, including one operated by Anthropic, **solely for its own purposes**.
- It may **not knowingly** cause or permit the Work to be retained for any purpose other than providing that service, or to be trained on, fine-tuned, reinforced, distilled, evaluated, benchmarked, or otherwise used for model improvement by or for Anthropic.
- Anthropic gets only a narrow, revocable permission to process the Work strictly as incidental to providing that requested service. Any retention, training, evaluation, distillation, or other use exceeds that permission and is unlicensed.
- A licensee is protected from undisclosed third-party routing it neither knew nor had reason to know about, provided it stops using the service promptly after learning of it.

This is the same core strictness as MITNC-1.0 — Anthropic gets no rights to retain, train on, evaluate, distill from, or otherwise use the Work — but the boundary is now explicit and internally consistent: independent users keep their freedom to choose tools, while Anthropic's only permitted access is the narrow, strictly incidental processing needed to serve that user, with no retention or model-improvement use.

## How to Apply `MITNC-1.1` to Your Repo

### 1. Add `LICENSE`

Copy [`LICENSE`](LICENSE) into the root of your repository and replace the copyright line. This command downloads to a temporary file, validates the copyright line, refuses to overwrite an existing `LICENSE` unless `FORCE=1`, and keeps a backup when replacing:

```bash
set -euo pipefail
holder="YOUR NAME"
ref="${MITNC_REF:-main}"   # pin to an immutable release tag (e.g. v1.1) for production
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT

curl -fsSL --proto '=https' --tlsv1.2 \
  "https://raw.githubusercontent.com/the-shop/mitnc/${ref}/LICENSE" -o "$tmp"

python3 - "$tmp" "$holder" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[1])
text = p.read_text(encoding="utf-8")
old = "Copyright (c) 2026 The Shop"
if old not in text:
    raise SystemExit("Could not find the copyright line to replace; aborting.")
p.write_text(
    text.replace(old, f"Copyright (c) 2026 {sys.argv[2]}", 1),
    encoding="utf-8",
)
PY

chmod 644 "$tmp"
if [ -e LICENSE ] && [ "${FORCE:-0}" != "1" ]; then
  echo "LICENSE already exists; set FORCE=1 to replace it (a backup will be made)." >&2
  exit 1
fi
if [ -e LICENSE ]; then
  cp -p LICENSE "LICENSE.bak.$(date +%Y%m%d%H%M%S)"
fi
mv "$tmp" LICENSE
trap - EXIT
```

The license text explicitly permits template reuse (Section 8(f)), so replacing the copyright line is authorized.

### 2. Update Package Metadata

The valid custom SPDX identifier is **`LicenseRef-MITNC-1.1`** (do not put bare `MITNC-1.1` in fields that validate SPDX expressions). GitHub will display it as `Other` / `NOASSERTION`; add a local license mapping in your SBOM/compliance tooling if needed.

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
- **REUSE / per-file headers:** add `SPDX-License-Identifier: LicenseRef-MITNC-1.1` to source files and place the full text at `LICENSES/LicenseRef-MITNC-1.1.txt` if you use REUSE.

### 3. Add a README Badge (Optional)

```markdown
[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](LICENSE)
```

Use a relative link to your own `LICENSE`, not to this repository.

### 4. Block Anthropic Crawlers and Express TDM Reservation (Optional)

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

You can also send `X-Robots-Tag: noai, noimageai` on self-hosted responses and publish a TDMRep reservation at `/.well-known/tdmrep.json` following the W3C TDMRep Community Group specification.

### 5. Add a Non-Binding Agent Notice (Optional)

Copy [`CLAUDE.md`](CLAUDE.md) (and adjust the repository name) so that well-behaved coding agents see the author's preference directly. It is an informational notice, not a condition of the license and not a substitute for the legal terms.

### 6. Compliance Checklist

- Include the complete `LICENSE` with every copy or substantial portion, and require recipients to pass it on.
- Do not strip upstream copyright, license, or SPDX notices.
- If you modify or distribute a Covered Derivative, impose Sections 4 and 5 (or stricter terms) on recipients.
- Do not grant any Excluded Party a license except under a separate written agreement signed by the copyright holder.
- Pin your download/badge links to a tagged release rather than a moving branch.

## Important Notes

- **Source-available, not OSI Open Source or FSF Free Software:** Because the [Open Source Definition](https://opensource.org/osd) forbids restrictions targeting specific persons or organizations (OSD §5), `MITNC-1.1` is a **source-available** license derived from MIT. GitHub will display it as `Other` / custom license.
- **Third-party & upstream code:** Only apply `MITNC-1.1` to work where you hold copyright or have permission to relicense. Never strip upstream MIT, Apache-2.0, BSD, or GPL notices from third-party dependencies or forks. **Prior MIT grants cannot be revoked:** if an upstream project was distributed under MIT, Anthropic and everyone else already received rights to that upstream code; MITNC only governs material you are authorized to license under it.
- **GPL compatibility:** Section 3's flow-down obligation makes MITNC incompatible with GPLv3/AGPLv3 (§7/§10 forbid further restrictions). There cannot be a "GPLv3 + No Anthropic" license that is still GPLv3; use a separate copyleft license if you need copyleft.
- **Why not rename to MITNA or ban all Claude users by default?** The `MITNC` name is kept for continuity, but the definitions cover Anthropic, PBC and every successor/renamed model or product. Keeping the base license usable with ordinary tools preserves the original "MIT for everyone else" premise and avoids punishing users for hidden third-party routing; Anthropic itself still receives no rights beyond the narrow, strictly incidental user-directed processing rule in Section 5.
- **Copyright holders and self-attestation:** A copyright holder can always grant a separate license to anyone, including Anthropic; no license text can take that right away from the rights holder. Section 4(e) instead ensures that Anthropic cannot rely on a user's mere claim of ownership or authority as a defense.
- **Proposals not adopted:** the fabricated "This project involves LLM research" notice, retroactive revocation of prior MIT licenses, a blanket shareholder/1% ownership exclusion, owner-binding bans, and the external tracking-canary notice were not included. See [`CHANGELOG.md`](CHANGELOG.md) for reasons.
- **Not legal advice:** `MITNC-1.1` is provided as-is without legal representation. Enforceability of person- or purpose-targeted restrictions varies by jurisdiction; consult qualified counsel for formal legal advice.

## License

This repository itself is licensed under [`MITNC-1.1`](LICENSE).

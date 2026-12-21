# Changelog

## MITNC-1.1 — 2026-12-20

This revision is based on a review of the repository's issues and pull requests
through 2026-12-20. It keeps the MITNC name and MIT-style core while fixing
internal contradictions, tightening enforcement boundaries, and adding safer
adoption tooling.

### Fixed in LICENSE

- **Resolved the 2(a)(iii) vs. 2(c) contradiction (issue #15, PR #4).**
  `Claude`/`Claude Code` are now defined as **Excluded Systems**, not as legal
  persons, and Section 5 gives an explicit, narrow user-directed processing
  rule: independent licensees may use tools of their choice, but Anthropic
  gets only a revocable permission strictly incidental to providing that
  service, with no retention, training, evaluation, benchmarking, distillation,
  or other model-improvement use. Undisclosed third-party routing is addressed
  with a knowledge standard and prompt-stop obligation.
- **Complete flow-down at every hop (issue #16).** Section 3 now requires the
  complete License at every copy, requires each recipient to pass the same
  obligations onward, voids purported licenses to Excluded Parties, and makes
  clear that a recipient's missing notice does not waive the copyright
  holder's rights.
- **Defined Covered Derivatives.** Includes datasets, weights, and benchmarks
  that incorporate, adapt, or are derived from the Work, while disclaiming any
  claim that mere access, reference, or independent creation makes a work a
  derivative; the obligation is expressly contractual where copyright does not
  subsist.
- **Excluded Party/System cleanup.** Separates legal persons from systems;
  covers renamed/successor models regardless of product name (issue #12);
  adds conduits, intermediaries, and subcontractors.
- **Anthropic-Supported Activity (issue #7, PR #7).** Bars licensees from
  knowingly using the Work in projects, evaluations, or deliverables
  specifically funded, commissioned, sponsored, directed, or resourced by
  Anthropic or its affiliates, whether directly or through intermediaries;
  general untied investment or credits alone do not make someone an Excluded
  Party.
- **Change of control.** A licensee that becomes an Excluded Party (merger,
  acquisition, change of control) loses its license automatically, with no
  cure.
- **Separate written license and no self-attestation (issue #50).** Only a
  separate written license signed by the copyright holder can authorize an
  Excluded Party; Excluded Parties cannot rely on oral, implied, or
  user-self-attested ownership claims. (The license cannot bind a copyright
  holder from granting permission, so the request for a literal
  "no-owner-exception" clause is not legally possible.)
- **Patent grant and reservation, database rights.** Adds an express patent
  and sui generis database-right license for permitted licensees, with patent
  litigation termination and complete reservation against Excluded Parties.
- **TDM reservation and RMI.** Keeps the EU DSM Art. 4(3) opt-out and
  equivalent reservation, adds machine-readable signal references
  (`robots.txt`, TDMRep, `X-Robots-Tag`), and prohibits removing license,
  SPDX, or rights-management notices.
- **Termination and cure cleanup.** Defines who may give written notice,
  preserves claims for pre-cure damages, denies cure to Excluded Parties and
  willful breaches, and clarifies compliant downstream recipients' direct
  rights.
- **Miscellaneous hardening.** Adds acceptance, severability/reformation,
  entire-license/conflicting-terms, no-waiver, governing-law, trademark
  reservation, template-reuse permission (fixes the self-reference problem
  with replacing the copyright line), and an independent-research/commentary
  clarification.
- **Preserved the original project's strictness.** Anthropic still receives
  no rights to retain, train on, evaluate, distill from, or otherwise use the
  Work. Section 5 only makes the original 2(c) boundary explicit: independent
  licensees keep their choice of tools, Anthropic's access is strictly
  incidental to serving that user, and any retention or model-improvement use
  is unlicensed. A blanket "no Claude use by anyone" ban, the optional strict
  addendum, and the source-sharing addendum were considered but are not part
  of this release because they go beyond the original project's scope and
  create a separate apparent-permission regime for prohibited use.
- **Adopted clarifications from PR #43 (NCSAL):** separate legal-person and
  system concepts, provenance-limited Covered Derivative definition,
  independent-research/commentary/safety-audit clarification, patent
  provisions, and template-reuse permission. The wholesale rename/rewrite of
  the license identity was not adopted.

### Fixed in README and tooling

- Replaced the unsafe installer with a UTF-8-safe script that verifies the
  copyright line, uses a temp file plus cleanup trap, refuses to overwrite an
  existing `LICENSE` unless `FORCE=1`, and backs up when forced.
- Badge links to the adopter's own relative `LICENSE`; added version-pinning
  advice and `LicenseRef-MITNC-1.1` metadata guidance (npm, Cargo, PEP 639,
  REUSE).
- Added `X-Robots-Tag` and TDMRep guidance alongside `robots.txt`; reiterated
  that `robots.txt` does not govern GitHub-hosted repositories.
- Added a non-binding [`CLAUDE.md`](CLAUDE.md) agent notice (issues #14/#33).
- Documented why prior MIT grants cannot be retroactively revoked, why GPLv3
  cannot be combined with this restriction (issue #10), and why GitHub displays
  it as `Other`.

### Proposals considered but not adopted

- **Rename to MITNA (issue #12):** brand continuity retained; definitions
  cover Anthropic and all renamed/successor models.
- **Fabricated "This project involves LLM research" notice (issue #32, PR #34):**
  rejected. A knowingly false statement to trigger another lab's policy is
  deceptive, not a reliable legal protection, and could undermine credibility.
- **Blanket shareholder / 1% ownership exclusion (issue #52, PR #34):**
  rejected as overbroad and likely to sweep in index funds, employees, and
  unrelated parties. Current control-based affiliate definition plus the
  Anthropic-Supported Activity rule targets actual control and project-specific
  support.
- **No-owner-exception clause (issue #50):** legally unavailable against the
  copyright holder; self-attestation defense added instead.
- **Retroactive revocation of prior MIT offers (issue #13 proposal 2):**
  rejected because vested MIT rights cannot be unilaterally withdrawn.
- **Commercial-licensing anchor (issue #13 proposal 1):** not required; the
  license already permits a separate written license and reserves all rights.
- **External access-tracking canary (PR #23):** not included in the license
  template; it adds a third-party privacy/logging dependency and is
  non-binding.
- **Bundling an external CLI (PR #54), adoption badges (PR #26), declauded
  badge (PR #9):** left to community/optional documentation rather than the
  canonical license files.
- **Alternative/opposite licenses (issues #39, #45; PR #37):** out of scope.

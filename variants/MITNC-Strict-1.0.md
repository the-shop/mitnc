# Optional strict variant (MITNC-Strict-1.0)

For projects that want to prohibit Claude from processing the Work even
at an independent user's direction, start with a copy of [MITNC-1.0](../LICENSE).
Add your copyright notice, keep all existing notices, change the title to MITNC-Strict-1.0 and use
`LicenseRef-MITNC-Strict-1.0`. Replace Section 2(c) in that copy with:

> (c) No Pass-Through or Claude Processing. No licensee may sublicense,
> transfer, sell, or knowingly provide the Work (or any derivative work,
> dataset, or weights derived from it) to an Excluded Party. Merely hosting
> or publishing the Work on a public repository or website does not breach
> this section.
>
> No licensee may submit any part of the Work or its modified versions to
> a Claude model for processing, direct such a model to retrieve that
> material, or use that material to train, fine-tune, or evaluate a Claude
> model. This applies to all models in Anthropic's Claude family, including
> access through Claude Code, APIs, agents, or third-party integrations,
> even when acting solely for the licensee's own purposes.

For example, asking Claude Code to review a covered file is prohibited
even if the provider retains no data. Using Claude on an unrelated project
without exposing covered material remains outside this restriction.

# When the instructions are the work

[Fieldcase 0.1.4.1](https://github.com/rainydesignstudio/fieldcase/releases/tag/0.1.4.1) ships workspace rules for coding agents. Its [rule for temporary tasks](https://github.com/rainydesignstudio/fieldcase/blob/0.1.4.1/product/en-US/AGENTS.md#L146) lets an agent edit files but forbids it from committing them.

Suppose a developer asks whether a commit is allowed. By the time the agent answers, it has already used the rule. Fieldcase chose to restrict which tools and models may read and apply that rule, even if the provider never stores it or uses it for training.

## Where the licenses differ

Under [MITNC-1.0 §2(c)](../LICENSE#L61-L70), independent licensees retain their choice of tools for their own non-Anthropic purposes. The same clause prohibits knowingly providing the work to an excluded party and grants Anthropic no rights to it.

Fieldcase made two linked changes in [its own license](https://github.com/rainydesignstudio/fieldcase/blob/0.1.4.1/LICENSE#L66-L126).

1. Section 2(c) makes the tool-choice provision subject to §2(e).
2. Section 2(e) bars every licensee from using any part of the covered work with Claude Code or any Claude model, directly or indirectly, even when acting solely for their own benefit.

The modified license carries its own identifier, `LicenseRef-Fieldcase-No-Claude-1.0`. Section 2(e) is a condition of the grant. It must accompany covered copies, redistributions, sublicenses and derivative works.

## What this means in practice

| Scenario | How Fieldcase §2(e) applies |
| --- | --- |
| Claude Code reads a covered rule using a non-Claude model. | Prohibited. The restriction names the tool itself. |
| Another editor routes the rule to a Claude model through a proxy. | Prohibited. The restriction also names the model family. |
| A maintainer distributes an adapter designed to feed those rules to Claude. | Prohibited. The restriction covers mechanisms intended to enable that use. |
| A developer uses Claude on an unrelated project without using covered material. | Outside the scope of this supplement. |

An editor can send `AGENTS.md` to a Claude model even if the repository has no `CLAUDE.md`. The [Fieldcase agent guide](https://github.com/rainydesignstudio/fieldcase/blob/0.1.4.1/product/en-US/docs/AGENT-GUIDE.md#L25) instructs agents to check the tool, model and recipients before sharing covered material. If the route is unclear, the agent must confirm it first.

[Fieldcase 0.1.4.0 and earlier](https://github.com/rainydesignstudio/fieldcase/blob/0.1.4.1/README.en-US.md#fieldcase-license) retain their MIT terms. Third-party components and unrelated user materials retain their own terms.

This example describes one project's decision. MITNC-1.0 itself remains unchanged.

# Exclusion register — MITNC-1.0

This file records the parties that `MITNC-1.0` excludes in advance, with the grounds, the scope, and the end status of each. The license in `LICENSE` governs; this register documents it and does not change it. If the two ever disagree, `LICENSE` wins and this file is wrong.

This register is not a finding by any institution, is not a claim that any exclusion is recognized, and is not legal advice.

## Scope of this register

This register records **one instrument**: the advance exclusion in `MITNC-1.0` §2, as published in this repository.

It does not describe, adopt, or govern any other project's exclusion, including:

- forks and variants maintained elsewhere — notably `48ytw4q7zg-sudo/all_license_na`, whose NA-1.3 and NA-STRICT-1.0 templates bind the exclusion to **the work being processed** rather than to the party, and state that there is no independent-user exception;
- any project that adopted an exclusion under a different name and a different scope.

The difference between these is not a difference of drafting. Given the same act — one person running one Claude product over this code — the two produce **different answers**: under this register the person is a licensee using a tool and is not excluded; under a work-bound rule the person is excluded. A project cannot hold both, and a licensee should not have to guess which is in force. One must be chosen, and this repository chooses the one written below.

If you arrived here from a fork or a variant, that fork's text governs your use of that fork.

## What this register is not

MITNC-1.0 is **not an open source license**. Under the Open Source Definition as it stands, §5 forbids discrimination against persons or groups, and an exclusion of a named party is that kind of discrimination however it is justified. Recording an exclusion honestly does not convert it into an open-source permission, and nothing here asks anyone to pretend otherwise.

## Boundary the entry must fix

The most common defect in an exclusion like this one is a scope that says “including its products” on one line and “excluding its users” on the next, leaving a reader to guess what separates them. The answer is **whose use it is**, not which tool was used, and it is written out below.

---

## E-001 — Anthropic, PBC

**Track:** advance exclusion, `special-condition exclusion (end date TBD)`.

**End date: TBD. The termination clause is not triggered.** Nothing in this register ends the exclusion on its own, and nothing in it promises that it will not end. It ends if the license text is amended to date or withdraw it.

### Grounds

On **2026-12-18**, Anthropic published [*Expanding our safeguards on AI research*](https://www.anthropic.com/news/expanding-safeguards-ai-research): from its next Opus model onward, public users are blocked from conducting LLM pretraining research — pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes — and released models' AI R&D capabilities are capped, while the company's own internal research models remain uncapped.

The ground is therefore the company's **own published policy**, not an allegation and not an institutional finding. **No independent finding exists, and recognition is not claimed.** What a reader can check is the document and its date; what they cannot check is an end date, because none has been set.

### Scope, line by line

| Line | Covered? | What it means in practice |
| --- | --- | --- |
| **1. The organization** | **Yes** | Anthropic, PBC and its affiliates are excluded as licensees. |
| **2. Its products** | **Only where the use is the company's** | Products are named to catch uses the company runs or benefits from: crawling, training, post-training, reinforcement learning, distillation, and evaluation pipelines, whether run by the company or on its behalf. |
| **3. The products' end users** | **No** | A person who uses a Claude product in their own capacity — to read this code, modify it, review it, or build on it — **is not excluded**. The licensee in that case is that person, and MITNC-1.0 does not reach them merely because of the tool they typed into. |
| **4. Its people** | **Only when acting for the company** | An employee, contractor, or officer is excluded when acting for the company or on its instructions. The same person acting privately, on their own account, is not excluded. |
| **5. The seam** | **Whose use, not which tool** | An individual's own use stays their own, even when the tool belongs to the company. It becomes the company's use when the output is fed into a pipeline the company operates, or when the work is done on the company's instructions or for its benefit. That leg is excluded; the earlier personal leg is not. |

### The question this answers directly

**“Someone runs a Claude product over this code — are they excluded?”**

No. They are a licensee using a tool. The exclusion follows the company, not the company's output reaching a third party.

**“What if that person works there?”**

Then the answer turns on capacity, not employment: doing it as part of the job, or for the company's benefit, is the company's use and is excluded; doing it privately is not.

**“What if they paste the code into a pipeline the company operates?”**

That is the company's use, and it is excluded — regardless of who pressed the button.

### What this entry does not establish

- It is not a claim that the exclusion is proportionate. On this track the proportionality test cannot be run, because there is no schedule to test it against, and no such claim is made.
- It is not a claim that others should adopt the same exclusion, or that the reasoning generalizes to other labs. If the same reasoning would exclude many, the scope was never narrow.
- It is not permanent by declaration. It is in force with no end scheduled.
- **It does not reach other instruments.** This entry's boundaries apply to `MITNC-1.0` §2 as published here. A fork whose rule is broader — for example one that excludes a person for processing the work through a listed product — is governed by that fork's text. The two cannot both be applied to one act, and this entry does not claim priority over the other.

### Change log for this entry

- **2026-12-21** — entry created. End date recorded as `TBD`, termination not triggered. Scope split into five lines, including the products-versus-users boundary that was previously ambiguous.
- **2026-12-21** — added an explicit limit on what this entry governs, after reading a sibling project that takes the opposite boundary (work-bound exclusion, no independent-user exception). The conflict is real: one act, two answers.
- **2026-12-21** — “Related” now points at that project's own policy and register documents rather than at the discussion thread, which is no longer where the decision lives.

---

## Objecting to an entry

Open an issue on this repository with the title `appeal: E-001` and say which line you dispute — the grounds, the scope, the end status, or the boundary. Disagreement on the scope lines is the most useful kind, because those lines are where this kind of register actually fails.

An objection does not automatically suspend the exclusion. The license controls, and it has no suspension mechanism.

## Related

The framework this register borrows its vocabulary from — the three tracks and the `TBD` label — is a separate draft at <https://github.com/1-dcjiang/for-human>. It is a proposal, unreviewed and unadopted. This register does not depend on it, and that draft does not endorse this entry.

The opposing reading is not hypothetical, and it is now written down on its own side rather than argued in a thread. `48ytw4q7zg-sudo/all_license_na` applies a work-bound version of the same idea across 13 license families, keeps the rule that there is no independent-user exception, and records its reasons and costs in two files of its own: [POLICY-DECISIONS.md](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/POLICY-DECISIONS.md) and [EXCLUSION-REGISTER.md](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/EXCLUSION-REGISTER.md). That project states the same `TBD` end status this register does, and labels its exclusions by evidence status — external fact, rights-holder policy choice, or unverified. The last of those labels is the more useful distinction, and it comes from there, not from here.

So the two projects agree on three things and disagree on one:

| | This register | NA-1.3 / NA-STRICT-1.0 |
| --- | --- | --- |
| End status | TBD, explicit | TBD, explicit |
| Is the exclusion recognized? | No | No |
| Who names the grounds? | The author | The rights holder |
| What is excluded | The party | The work |

That last row is the disagreement, and both sides have now stated it as a choice rather than as a default. Neither document is wrong about its own text; a licensee using one of them should know which one they are holding.

# We Support MITNC

Project maintainers can opt in to share how they use MITNC. Each entry documents a specific release or revision. Follow the **License** link for the actual terms. A listing implies no endorsement or legal review by The Shop.

## Projects

| Project | Maintainer | From | MITNC base | Form | License | Example |
| --- | --- | --- | --- | --- | --- | --- |
| [Fieldcase](https://github.com/rainydesignstudio/fieldcase) | [rainydesignstudio](https://github.com/rainydesignstudio) | [0.1.4.1](https://github.com/rainydesignstudio/fieldcase/releases/tag/0.1.4.1) | [MITNC-1.0](https://github.com/the-shop/mitnc/blob/c60939f0d38bcd3368c16680de33d2cf96adb87a/LICENSE) | Supplemented (§2(e), Claude use) | [Fieldcase No Claude](https://github.com/rainydesignstudio/fieldcase/blob/1e8eb2b67d454f7a80ec16b90c80829b69a7020b/LICENSE) | [Agent instructions](fieldcase-rainydesignstudio.md) |

## Add a project

One row is enough. A maintainer of the listed project must open the pull request or confirm the entry in a public comment on it.

1. Link the project and its maintainer. Name the component if the terms cover only part of the project. Sort by project name, then repository owner.
2. In **From**, link the first release under these terms. For projects without releases, link the first public commit that applied them.
3. Link **MITNC base** to the upstream text used and **License** to the full terms shipped at that revision, including any supplement. Pin both links to tags or commits.
4. Choose a **Form** below. If the terms differ, briefly identify the change in that cell.
5. For **Example**, use `—` or link to a short case study in this directory. Name it `<project>-<owner>.md` using lowercase letters, digits and hyphens. Explain the decision, its scope and one practical consequence.

## Choose a form

- **Original** uses MITNC without additional terms. Only copyright details and formatting may differ.
- **Supplemented** adds terms in a named clause or document. Any edits to the base terms serve only to reference that supplement.
- **Modified** covers any other substantive change to the base terms, with or without a supplement.

## Maintain the index

- Before merging, verify maintainer confirmation and check the links, scope and classification against the cited texts. Resolve discrepancies with the contributor.
- Anyone can propose a correction by pull request with public evidence. When repairing a link, preserve the revision it identifies.
- If the terms change or adoption ends, keep the original links. Add `Historical` in **From** and link to the change. Add a new row for new MITNC-based terms. Releases with unchanged terms need no update.
- A project maintainer can withdraw an entry by opening a pull request to remove its row and any example used only by that row.

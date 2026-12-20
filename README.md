# No-Claude Source-Available License (NCSAL-1.0)

NCSAL-1.0 is a custom, restrictive, source-available license. It is not an Open Source license approved by the Open Source Initiative and is not affiliated with, sponsored by, or endorsed by the Massachusetts Institute of Technology.

## Package contents

- `LICENSE` — operative terms for a Work released under NCSAL-1.0.
- `LICENCE-REUSE` — reuse terms for the canonical NCSAL-1.0 text itself.
- `NOTICE` — adoption and attribution notice.
- `RATIONALE.md` — explanatory design rationale and limitations.
- `FAQ.md` — practical explanations; the operative `LICENSE` controls.
- `CHANGELOG.md` — release history.
- `CONTRIBUTOR-AGREEMENT.md` — optional written patent-grant assent record.
- `CONTRACTUAL-ASSENT-GUIDE.md` — implementation guidance for obtaining valid assent to the Contractual Layer.
- `.well-known/tdmrep.json` — W3C TDM Reservation Protocol template.
- `robots.txt` — supplemental crawler directives.
- `config/cloudflare/_headers` and `config/nginx/tdm-reservation.conf` — example HTTP response-header configurations.
- `MANIFEST.sha256` — SHA-256 checksums for package files.

## Applying NCSAL-1.0 to a Work

1. Identify the Work and the person or entity applying the License.
2. Identify the applicable rights holder(s) and confirm authority for each right being granted.
3. Replace the copyright placeholder in `LICENSE` with the applicable year and rights holder(s).
4. Include the complete `LICENSE` with the Work and retain the required notice in copies or substantial portions.
5. Identify third-party components, files, data, and other materials governed by separate terms.
6. State clearly which files or resources are covered where the distribution contains mixed-rights material.
7. Publish TDM reservation signals only for resources for which the deploying rights holder controls the relevant rights and intends to make the reservation.
8. Keep a record of the exact NCSAL version distributed with each release.

Each adopter applies NCSAL-1.0 independently to its own Work. No central NCSAL licensing authority, membership, certification, or approval is required.

## Contractual assent

The Intellectual Property License Layer and Contractual Layer are distinct. The Contractual Layer applies only where the relevant recipient has validly assented under applicable law. Merely placing a copy of the License in a repository, displaying a notice, or making a Work downloadable does not necessarily establish contractual assent. See `CONTRACTUAL-ASSENT-GUIDE.md`.

## TDM deployment scope

The supplied TDM configuration examples reserve the entire path scope to which they are applied. On a host containing mixed-rights content, narrow the JSON `location` and HTTP header scope to resources for which the deploying rights holder has authority and intends to reserve TDM rights. Verify the actual deployed response headers and `/.well-known/tdmrep.json` response.

The TDM Reservation Protocol signal and `robots.txt` directives are technical communication mechanisms. They are not access controls, do not authenticate a rights holder, and do not independently guarantee legal effectiveness in every jurisdiction.

## Legal character

NCSAL-1.0 grants only rights that the relevant rights holder or contributor owns or is authorised to license. Contractual restrictions require valid assent and remain subject to applicable law. Mandatory statutory exceptions, limitations, and defences are preserved. The interpretation and enforceability of particular provisions may vary by jurisdiction and facts.

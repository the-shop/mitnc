# NCSAL-1.0 — Rationale and Design Notes

**License identifier:** `LicenseRef-NCSAL-1.0`

## 1. Purpose

NCSAL-1.0 is a source-available, custom restrictive licence designed to let a rights holder make a Work available to eligible recipients while withholding permission from Anthropic, PBC and the defined categories of persons and systems acting for or on its behalf.

NCSAL is not an OSI-approved Open Source licence. It is not affiliated with, sponsored by, or endorsed by the Massachusetts Institute of Technology. 
## 2. Decentralised adoption

NCSAL does not require a central owner, steward, certification body, membership organisation, or licensing authority. Each adopter acts as Licensor only for the Work and rights that the adopter owns or is authorised to license.

The copyright notice in the operative licence identifies the rights holder(s) of the Work. It does not identify an owner of the NCSAL text. The licence text's separate reuse notice addresses reuse of the canonical licence text.

## 3. Two legal layers

The licence distinguishes:

- **Intellectual Property License Layer:** permissions concerning copyright and patents, limited by the scope of rights the relevant rights holder can grant and by the exclusion of Excluded Parties.
- **Contractual Layer:** additional covenants, including restrictions concerning certain computational outputs and model artefacts, no-pass-through, authorised submissions, provenance notices, and contractual dispute provisions. These obligations bind an eligible recipient only where valid contractual assent exists under applicable law.

The distinction is deliberate. A contractual promise concerning an output does not, merely by being written into a licence, create copyright in that output or establish that every downstream use is copyright infringement. Remedies for reserved IP rights and remedies for contractual breaches are addressed separately in Section 2.12, and each depends on the relevant cause of action and applicable legal standards.

## 4. Computational outputs and model artefacts

The definitions use materiality and provenance concepts to avoid treating mere proximity to a dataset, incidental exposure, or co-location as proof that a Work materially shaped an output or model.

The relevant question is evidence-based. Reasonably available evidence may include dataset composition, provenance records, training or processing documentation, and the manner in which the Work was used. A failure to keep records is not, by itself, proof either that a material contribution occurred or that it did not occur.

The definition of intentional use focuses on deliberate selection or inclusion as an input to the relevant activity, rather than mere presence in a broader dataset.

## 5. Independent research and public availability

NCSAL distinguishes the provision of the Work or protected portions to an Excluded Party from independent commentary, criticism, research findings, and safety-audit publications that do not reproduce protected portions. Public hosting is not, by itself, treated as a contractual pass-through.

Nothing in the licence is intended to remove mandatory statutory exceptions, limitations, or defences. Their scope and application remain questions of applicable law.

## 6. TDM reservations and technical signals

A rights holder may use machine-readable TDM reservation signals, including the W3C TDM Reservation Protocol and robots.txt directives, to communicate its reservation. These signals are notice and interoperability mechanisms; they are not access controls, do not authenticate the rights holder, and do not independently guarantee that a reservation is legally effective in every jurisdiction or for every resource. The protocol's JSON document uses a root array and integer values for `tdm-reservation` (for example, `1`), and its HTTP header field is written `tdm-reservation: 1` in the protocol's canonical lowercase form.

The TDM Reservation Protocol uses `tdm-reservation: 1` to express that TDM rights are reserved. The companion configuration files in this package are templates and must be deployed only for resources over which the deploying rights holder has authority.

## 7. Patent contributions

The patent grant is made only by a **Patent-Licensing Contributor**: a Contributor who has validly assented to the patent grant or separately agreed in writing to grant the relevant patent rights. The grant is limited to claims that contributor can license and that are necessarily infringed by the relevant Contribution alone or in combination with the Work to which it was submitted. Incorporation or acceptance alone does not establish patent ownership, authority, or assent.

## 8. Limits of this document

This rationale explains design choices; it does not expand, narrow, or replace the operative text of NCSAL-1.0. If this document conflicts with the operative licence, the operative licence controls. The interpretation and enforceability of particular provisions depend on applicable law and the facts of the relevant use. In particular, a restriction concerning use of a Work or related artefacts in or for a commercial product may be treated differently across jurisdictions and legal causes of action. A contractual restriction does not itself create copyright in otherwise unprotected outputs, ideas, facts, methods, or model parameters.

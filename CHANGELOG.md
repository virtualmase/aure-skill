# Changelog

## 0.2.0 — 2026-08-27

This release adds bounded automated accessibility issue-finding to the public AURE Skill workflow.

| Added or changed | Purpose |
|---|---|
| `check_accessibility.py` | Inspects one permitted public HTTPS URL or local HTML file for a limited set of WCAG 2.2-oriented static signals. |
| Automated-check scope map | Documents each machine-detectable signal, associated WCAG reference, and manual testing that remains required. |
| Clean and failing checker fixtures | Demonstrate both the expected zero-finding static path and detection of common missing semantic information. |
| Custom UX claim-review example | Records the live AURE static-check result narrowly and explicitly rejects interpreting zero static findings as WCAG conformance. |
| Repository validation expansion | Ensures the new checker, scope reference, fixture, and custom claim record are present and valid. |
| LinkedIn and X templates | Provides review-ready, channel-specific release copy that accurately states scope and limits. |
| `AURE-CHG-2026-0002` | Preserves the changed surface, evidence, re-checks, monitor, pause condition, and rollback path. |

This release does **not** certify WCAG 2.2 conformance, assess all WCAG success criteria, determine visual contrast, simulate real assistive technology, prove user task success, or authorize a public accessibility statement. A zero-finding report covers only the checker’s documented automated scope.

## 0.1.0 — 2026-08-27

This is the initial public standalone release of AURE Skill.

| Added | Purpose |
|---|---|
| Source-bounded claim-research workflow | Keeps claim wording, evidence, limitation, confidence, permission, and next action distinct. |
| Five explicit claim states | Supports `supported`, `partially_supported`, `not_assessable`, `contradicted_or_risk`, and `needs_owner_review` without forcing a binary verdict. |
| Reader-journey and accessibility checks | Tests whether a reader can move from a public claim to source, limitation, correction path, and responsible next action. |
| Claim-review validator and public synthetic example | Locally validates structure, public evidence links, claim states, handoff controls, and sensitive-data exclusions without network access. |
| Dated UX/UI/CX research note | Documents the live sources and bounded reasoning for the initial skill refinements. |
| Public contribution, security, community, and material-change records | Provides correction, responsible disclosure, transparent sharing, and versioned update paths. |

This release does **not** certify any organization or AI system; validate external sources; create an independent review; prove AURE’s user outcomes or accessibility conformance; or authorize publication, deployment, outreach, data collection, spending, or other external action.

# Changelog

## 0.4.0 — 2026-08-27

This release makes manual accessibility test records machine-checkable and adds unit tests for the validator’s critical boundaries.

| Added or changed | Purpose |
|---|---|
| `validate_manual_accessibility_record.py` | Validates stable test/task/finding identifiers, public data classification, required environment/task evidence, release-boundary fields, and sensitive-data exclusions. |
| Fail-closed decision rule | Rejects a `release` decision while a task is blocked/has a concern or a material finding remains open. |
| Unit-test suite | Six standard-library tests cover valid records, sensitive fields, blocked tasks, unresolved findings, duplicate task IDs, and non-HTTPS targets. |
| Manual-record fixture | Provides a safe, reproducible valid example for local validation. |
| Third target URL review | Adds `AURE-REV-2026-0004` for the public ARM technical-reference landing page, preserving visible disclosures and leaving reader comprehension unassessable. |
| AURE Skill 0.3.0 announcements | Adds exact, review-ready LinkedIn and X drafts for the existing 0.3.0 release; no social post is sent. |
| `AURE-CHG-2026-0004` | Records the changed validator surface, test plan, monitor, pause condition, containment, and rollback route. |

This release does **not** score accessibility, certify WCAG conformance, evaluate a real user journey, validate linked organizations, or turn a record-validation pass into release authority. A named human owner remains responsible for any consequential decision.

## 0.3.0 — 2026-08-27

This release adds a practical manual-accessibility testing layer to the AURE Skill.

| Added or changed | Purpose |
|---|---|
| Manual accessibility testing guide | Provides a bounded procedure for keyboard-only use, screen-reader review, visual contrast and reflow checks, motion/timing, forms/error recovery, and AI claim/source/limitation/correction journeys. |
| Manual test record template | Preserves route, environment, scope, task results, findings, re-test, accountable owner, pause condition, and release boundary. |
| Second custom landing-page UX claim review | Records visible ARM landing-page observations and leaves contact-path task success and accessibility unassessable without a manual test. |
| Repository validation expansion | Requires the guide, test record, change record, and third validated claim-review example. |
| `AURE-CHG-2026-0003` | Documents the changed surface, source basis, narrow validation result, monitor, pause condition, and rollback path. |

This release does **not** certify WCAG 2.2 conformance, evaluate a complete user journey, test a real contact submission, inspect protected systems, prove usability or conversion, or authorize an ARM landing-page change. The guide creates a disciplined review method; a named human owner remains responsible for release decisions.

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

# AURE Skill

**AURE Skill** is an open, source-bounded method for researching and reviewing public AI-related claims. It helps a reader distinguish the statement being assessed from the evidence, limitation, confidence, correction path, and next accountable action.

> Observation before conclusion. Evidence before assertion. Review before external action.

This repository is a reusable skill package and local validator. It does **not** certify AI systems, security, compliance, performance, or commercial outcomes; it does not expose AURE’s private customer, governance, monitoring, credential, or operational records.

## What It Provides

| Component | Purpose |
|---|---|
| [`skill/SKILL.md`](skill/SKILL.md) | The AURE claim-research workflow for framed, source-bounded claim reviews. |
| [`skill/templates/public-claim-review.md`](skill/templates/public-claim-review.md) | A copyable review format for claims, evidence, limitations, confidence, corrections, reader experience, and handoff. |
| [`skill/templates/skill-change-record.md`](skill/templates/skill-change-record.md) | A record for material changes to the workflow, source types, validators, or approval boundaries. |
| [`skill/templates/manual-accessibility-test-record.md`](skill/templates/manual-accessibility-test-record.md) | A reusable test record for a scoped manual accessibility journey, findings, re-test, and release boundary. |
| [`skill/references/live-market-research-2026-08-27.md`](skill/references/live-market-research-2026-08-27.md) | Dated UX/UI/CX research that informed the initial standalone release. |
| [`references/manual-accessibility-testing-guide.md`](references/manual-accessibility-testing-guide.md) | Step-by-step guide for manual keyboard, screen-reader, visual/reflow, forms, motion, and AI-claim journey testing. |
| [`scripts/validate_claim_review.py`](scripts/validate_claim_review.py) | A dependency-free local validator for structured public claim-review records. |
| [`scripts/check_accessibility.py`](scripts/check_accessibility.py) | A dependency-free static checker for a bounded set of WCAG 2.2-oriented HTML signals. |
| [`scripts/validate_manual_accessibility_record.py`](scripts/validate_manual_accessibility_record.py) | A dependency-free validator for structured manual test records, including a fail-closed release-decision boundary. |
| [`tests/test_manual_accessibility_record.py`](tests/test_manual_accessibility_record.py) | Six standard-library unit tests covering accepted records and rejected sensitive, incomplete, duplicate, blocked, and unresolved-finding cases. |
| [`examples/valid-public-claim-review.json`](examples/valid-public-claim-review.json) | A source-bounded example that demonstrates supported, contradicted/risk, and not-assessable states. |
| [`examples/custom-ux-claim-review.json`](examples/custom-ux-claim-review.json) | A custom UX claim test showing how to record a bounded automated static-check result. |
| [`examples/landing-page-ux-claim-review.json`](examples/landing-page-ux-claim-review.json) | A second custom UX claim review based on visible ARM landing-page content, with task success and accessibility appropriately left unassessable. |
| [`examples/technical-reference-ux-claim-review.json`](examples/technical-reference-ux-claim-review.json) | A third target URL review that preserves the technical-reference page’s visible commercial-link boundary and leaves reader comprehension unassessable. |
| [`examples/valid-manual-accessibility-test-record.json`](examples/valid-manual-accessibility-test-record.json) | A safe manual test-record fixture for the new validator. |
| [`announcements/aure-skill-0.3.0-linkedin-and-x.md`](announcements/aure-skill-0.3.0-linkedin-and-x.md) | Exact review-ready LinkedIn and X copy for the existing AURE Skill 0.3.0 release. |
| [`references/automated-accessibility-check-scope.md`](references/automated-accessibility-check-scope.md) | Scope map from automated signals to WCAG 2.2 criteria and required manual checks. |
| [`docs/AURE-CHG-2026-0001.md`](docs/AURE-CHG-2026-0001.md) | Versioned record of the initial public skill refinement, checks, monitor, pause condition, and rollback path. |
| [`docs/AURE-CHG-2026-0003.md`](docs/AURE-CHG-2026-0003.md) | Versioned record for the manual-testing guide and second landing-page UX claim review. |

## Quick Start

Read [`skill/SKILL.md`](skill/SKILL.md), copy the public-claim-review template, and retain original source links and access dates. Validate a completed JSON review locally:

```bash
python3 scripts/validate_claim_review.py examples/valid-public-claim-review.json
python3 scripts/validate_manual_accessibility_record.py examples/valid-manual-accessibility-test-record.json
python3 -m unittest discover -s tests -v
python3 scripts/check_accessibility.py https://aure.autonomousresourcemanagement.com/ --json-out accessibility-report.json
```

The claim validator checks structure, stable identifiers, public HTTPS locators, evidence-to-claim links, permitted claim and correction states, required handoff controls, and sensitive-data key exclusions. It performs **no network access**, does not determine whether a claim is true, and does not authorize publication or other action.

The accessibility checker retrieves one permitted public HTTPS URL or reads one local HTML file, then checks a limited set of static signals: document language and title, missing image alternatives, detectable names for controls and links, iframe titles, duplicate IDs, heading anomalies, and selected viewport, timing, and focus-order risks. A report with zero automatic findings is **not** WCAG 2.2 conformance. Complete keyboard, screen-reader, contrast, zoom/reflow, motion, error recovery, and representative-user checks with the [manual testing guide](references/manual-accessibility-testing-guide.md) and its [test record](skill/templates/manual-accessibility-test-record.md).

## Core Workflow

```text
frame claim → observe source → classify evidence state → review reader journey
                  ↓                                         ↓
            record limitation ← hand off accountable next action
```

A claim review can result in narrow supported wording, a correction request, missing-evidence intake, an owner-review escalation, a reversible experience test, or a stop. It should never silently turn an unknown or a source citation into proof of a broad capability or outcome.

## UX/UI/CX Refinement

The initial release was tested against current guidance on source presentation, transparent AI-interface limitations, accessible interaction, and risk governance. The public method therefore requires source-adjacent claim evidence, visible plain-language limits, meaningful correction routes, reader-journey checks, and a human-owned monitor/pause/rollback handoff. See the [dated research note](skill/references/live-market-research-2026-08-27.md) for sources and limits.

## Contributing and Community Use

Community contributions that improve source quality, clarify a boundary, make the method more accessible, or add a safe synthetic example are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Do not include secrets, personal data, customer material, restricted evidence, raw security reports, or unsupported claims. Use [SECURITY.md](SECURITY.md) for private vulnerability reporting.

For the initial transparent release note and bounded community-sharing plan, see [COMMUNITY.md](COMMUNITY.md). The repository is provided under the [MIT License](LICENSE).

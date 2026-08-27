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
| [`skill/references/live-market-research-2026-08-27.md`](skill/references/live-market-research-2026-08-27.md) | Dated UX/UI/CX research that informed the initial standalone release. |
| [`scripts/validate_claim_review.py`](scripts/validate_claim_review.py) | A dependency-free local validator for structured public claim-review records. |
| [`examples/valid-public-claim-review.json`](examples/valid-public-claim-review.json) | A source-bounded example that demonstrates supported, contradicted/risk, and not-assessable states. |
| [`docs/AURE-CHG-2026-0001.md`](docs/AURE-CHG-2026-0001.md) | Versioned record of the initial public skill refinement, checks, monitor, pause condition, and rollback path. |

## Quick Start

Read [`skill/SKILL.md`](skill/SKILL.md), copy the public-claim-review template, and retain original source links and access dates. Validate a completed JSON review locally:

```bash
python3 scripts/validate_claim_review.py examples/valid-public-claim-review.json
```

The validator checks structure, stable identifiers, public HTTPS locators, evidence-to-claim links, permitted claim and correction states, required handoff controls, and sensitive-data key exclusions. It performs **no network access**, does not determine whether a claim is true, and does not authorize publication or other action.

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

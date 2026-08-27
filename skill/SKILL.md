---
name: aure-claim-research
description: Establish a source-bounded, reviewable evidence base for AI-autonomy and AI-capability claims. Use for claim audits, public evidence reviews, AI-system transparency checks, WCAG 2.2-oriented static accessibility checks, source verification, correction pathways, and decision preparation where observations, evidence, confidence, permissions, and approval boundaries must remain distinct.
---

# AURE Claim Research

Use this skill to turn a bounded question about an AI system, product, or public claim into an inspectable evidence review. The output is a decision aid—not certification, independent assurance, legal advice, security review, a performance forecast, or permission to act.

> A claim is not its evidence. An observed source is not an outcome. A review is not an authorization.

## Intake

Record the property, reader, target claim, intended decision, jurisdiction or sector limit, time horizon, public/private classification, named accountable reviewer, and correction contact. State whether the work reviews a public surface, authorized internal material, or a protected record. Do not proceed with private, sensitive, customer, credential, or operational data unless the appropriate owner has authorized access and handling.

## Workflow

1. **Frame.** Restate the question as testable claim wording. State what evidence could support, narrow, contradict, or leave it unassessable. Do not begin from a desired conclusion.
2. **Observe.** Capture the exact public statement or reproducible behavior, source locator, publisher or owner, access date, relevant excerpt or observation, and scope limitation. Use `templates/public-claim-review.md`.
3. **Classify.** Apply one state to each claim: `supported`, `partially_supported`, `not_assessable`, `contradicted_or_risk`, or `needs_owner_review`. A state applies only to the cited evidence and date—not to the broader organization, market, or future behavior.
4. **Review the experience.** For a public AI interface, assess whether a reader can identify the claim, find the source near the claim, understand the system’s limit, discover the next responsible action, and submit a correction. Review keyboard access, semantic headings, focus behavior, plain language, contrast, error/recovery paths, and narrow-screen use where the artifact is interactive.
5. **Run bounded automated checks.** Run `scripts/check_accessibility.py` against one permitted public HTTPS URL or local HTML file. Record its report as static issue-finding evidence only. It checks a limited set of detectable signals, including document language and title, image text alternatives, form and interactive names, iframe titles, duplicate IDs, selected focus-order risks, and selected viewport/timing signals.
6. **Run manual accessibility checks.** Follow `references/manual-accessibility-testing-guide.md` and record the tested journey, environment, assistive technology, keyboard behavior, visual/reflow state, findings, re-test, owner, and pause condition in `templates/manual-accessibility-test-record.md`. Use synthetic, public, or authorized data only.
7. **Decide.** Produce a bounded next action: correct public wording, request evidence, route to an accountable reviewer, test a reversible interface change, retain a documented limit, or stop. The skill may draft; it may not publish, deploy, contact a third party, or alter a record without explicit approval.
8. **Close and re-check.** Record confidence, open questions, correction status, owner, next review date, monitor, pause condition, and rollback or containment route. Preserve prior review versions rather than rewriting history.

## Evidence Requirements

Prefer direct, current, primary, or standards-based sources. Use `references/live-market-research-2026-08-27.md` before applying the public-interface refinements. Track the source’s access date and limits. Treat competitor pages, search snippets, unverified citations, anonymous posts, and AI-generated summaries as leads, not sufficient proof.

A source entry requires an immutable ID, locator, access date, source type, evidence tier, observation, scope, and limitation. A public claim review requires at least one source reference. Sources may be internal or protected while the claim is public, but do not copy restricted material into a public report.

## Claim States and Confidence

| State | Meaning | Permitted next action |
|---|---|---|
| `supported` | The exact cited source supports the bounded wording. | Use the narrow wording with the source and limitation. |
| `partially_supported` | Some wording is supported, but a material qualifier, scope, or outcome remains unsupported. | Narrow the wording or request missing evidence. |
| `not_assessable` | The available evidence cannot determine the claim. | State the gap; do not infer a favorable or unfavorable result. |
| `contradicted_or_risk` | A cited source conflicts with the claim or reveals a material boundary risk. | Do not repeat the claim as fact; route correction or review. |
| `needs_owner_review` | The evidence may be relevant but permission, sensitivity, or accountable interpretation is unresolved. | Pause external use and route to the named owner. |

Use `high`, `moderate`, or `low` confidence with a short reason. Confidence describes the quality and applicability of evidence, not the truth of an uncited conclusion.

## UX/UI/CX Refinements

Make evidence easy to verify in the context in which it is used. Place a meaningful source label near the claim it supports; a generic “source” link or hidden footer is not enough. Do not present generated step-by-step reasoning as a faithful account of model computation. Use neutral language about AI operation and pair a clear, visible limitation with a specific user action, such as “inspect the cited source” or “request a correction.” [1]

Treat accessibility as a design and verification responsibility. Apply the relevant WCAG 2.2 success criteria to the actual interface; an automated scan or a design review does not itself establish conformance. The bundled static checker is a repeatable first pass, not a conformance engine: it cannot reliably evaluate keyboard behavior, screen-reader output, dynamic updates, contrast, zoom/reflow, target size, motion, time limits, error recovery, or representative user task success. Follow `references/manual-accessibility-testing-guide.md` and use the bundled manual test record before making any accessibility assertion. [2]

Treat trust as a reader journey. A review should let a reader move from claim → source → limitation → correction or next accountable action without guessing who owns the decision. Test this journey with real target users before asserting that it works well.

## Validation and Handoff

Validate structured reviews before release:

```bash
python3 scripts/validate_claim_review.py examples/valid-public-claim-review.json
python3 scripts/validate_manual_accessibility_record.py examples/valid-manual-accessibility-test-record.json
python3 -m unittest discover -s tests -v
python3 scripts/check_accessibility.py https://example.org/ --json-out accessibility-report.json
```

Run the structured-claim validator and, where relevant, the bounded static accessibility checker locally. Validate each completed structured manual test record with `scripts/validate_manual_accessibility_record.py`; the validator rejects a release decision while a task is blocked/has a concern or a material finding remains open. Run its standard-library unit suite before changing the validation rules. Then conduct and preserve a scoped manual review before making any accessibility statement. Complete human review of wording, sources, permissions, accessibility implications, and public-risk boundaries. For a material change to this skill, start from `templates/skill-change-record.md` and preserve a versioned change record.

Deliver a claims matrix, source log, experience observations, open questions, recommended next action, and named handoff role. Cite public sources directly. State what the review does not establish.

## Boundaries

Do not invent sources, convert absence of evidence into evidence, infer private architecture, expose protected data, claim independent validation when reviewing an owned property, certify safety/security/compliance, or let a passing validation script substitute for expert or owner review. Do not automatically publish conclusions or take external action.

## References

[1]: https://www.nngroup.com/articles/explainable-ai/ "Nielsen Norman Group: Explainable AI in Chat Interfaces, 12 December 2025"
[2]: https://www.w3.org/WAI/standards-guidelines/wcag/ "W3C Web Content Accessibility Guidelines (WCAG) 2 Overview"

# Live UX/UI/CX Research Note — 2026-08-27

## Scope and Question

This note tests the public AURE claim-review workflow against current guidance on AI-interface transparency, risk management, and accessible evidence presentation. It does **not** assess AURE’s commercial performance, certify its public interface, or evaluate protected AURE operations.

> Research question: What minimum interaction and evidence patterns help a reader inspect an AI-related claim without mistaking a source, a review, or an interface explanation for an outcome, authorization, or certification?

## Sources Reviewed

| Source | Accessed | Relevant observation | Limitation |
|---|---|---|---|
| [Nielsen Norman Group, *Explainable AI in Chat Interfaces*](https://www.nngroup.com/articles/explainable-ai/) | 2026-08-27 | The article recommends source presentation near the related claim, meaningful labels, visible plain-language limitations, and an action that helps users verify outputs. It also cautions that step-by-step model explanations can be unfaithful. [1] | Practitioner research and guidance; it does not establish how a particular AURE audience behaves. |
| [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) | 2026-08-27 | NIST describes a voluntary framework for incorporating trustworthiness considerations into AI-system design, development, use, and evaluation; it identifies governance, mapping, measurement, and management as related resources. [2] | Voluntary, broad framework; it is not a product-specific approval or certification method. |
| [W3C WCAG 2 Overview](https://www.w3.org/WAI/standards-guidelines/wcag/) | 2026-08-27 | WCAG 2.2 provides testable success criteria under perceivable, operable, understandable, and robust principles, and applies to AI web interfaces. [3] | A source review or automated test does not itself establish conformance for a live interface. |
| [European Commission AI transparency guidance](https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations) | 2026-08-27 | The Commission’s guidance describes transparency obligations for certain AI systems, including informing people when they interact directly with AI and related labeling requirements. [4] | Regulatory scope depends on facts and jurisdiction. This is background context, not legal advice or a claim that the AURE skill triggers any particular obligation. |

## Public-Surface Observation

The AURE public proof surface uses an inspectable sequence of **observe → record → review → decide** and distinguishes public artifacts from protected review controls. Its public self-review also labels conflicted self-assessment, shows supported/not-assessable/contradicted states, and presents a correction path. These are design patterns to preserve in a reusable skill, not independent evidence of AURE outcomes.

## Refinements Adopted

| Refinement | Why it was added | Bound |
|---|---|---|
| Source-adjacent claim review | Readers need a practical route from a statement to the relevant evidence and limitation. [1] | A source link remains evidence for a bounded statement, not general proof of an organization or system. |
| Explicit `partially_supported` and `needs_owner_review` states | Binary pass/fail language can hide scope gaps, permission issues, and uncertainty. | A claim state is tied to cited evidence and date; it is not certification. |
| Confidence reason and correction status | The review now makes evidence quality and correction handling visible instead of implying finality. | Confidence does not replace a named reviewer or owner. |
| Human-controlled handoff, monitor, pause condition, and rollback path | Trustworthy AI practice requires governance and risk handling that remain distinct from a claim display. [2] | The record describes a review workflow; it does not create monitoring infrastructure or authorize action. |
| Reader-journey and accessibility checks | An evidence interface must let users find claims, sources, limits, and corrections in an understandable, operable form. [1] [3] | Each deployed interface needs its own accessibility evaluation. |
| Neutral language about model explanation | Generated reasoning may not faithfully represent system computation. [1] | AURE records observable evidence and declared limitations rather than claiming model-internal explanations. |

## Open Questions

The public evidence supports workflow refinements, not a quantitative conclusion about AURE user comprehension, conversion, trust calibration, or accessibility conformance. Those require a scoped AURE interface review and testing with relevant users. Regulatory applicability requires qualified legal review in the relevant context.

## References

[1]: https://www.nngroup.com/articles/explainable-ai/ "Nielsen Norman Group: Explainable AI in Chat Interfaces"
[2]: https://www.nist.gov/itl/ai-risk-management-framework "NIST AI Risk Management Framework"
[3]: https://www.w3.org/WAI/standards-guidelines/wcag/ "W3C Web Content Accessibility Guidelines (WCAG) 2 Overview"
[4]: https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations "European Commission: Guidelines on transparency obligations for providers and deployers of certain AI systems"

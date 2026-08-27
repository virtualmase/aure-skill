# Contributing to AURE Skill

Contributions are welcome when they make public claim review more evidence-led, accessible, portable, or understandable. This repository is designed for useful scrutiny, not for producing unsupported favorable conclusions about AI systems or organizations.

## Contribution Process

For a material new workflow, structured field, validator rule, source type, or public claim state, first open a focused issue or discussion. Describe the user problem, bounded decision, example use case, evidence or source basis, expected benefit, limitations, and how the change will be evaluated.

Use a focused branch and pull request. Explain both **what** changed and **why** it helps a reader inspect a claim more responsibly. Preserve prior records and avoid unrelated refactoring.

## Skill and Example Requirements

Keep the `skill/SKILL.md` entry point concise and imperative. Place detailed methods in `skill/references/` and copyable structures in `skill/templates/`. Add a stable identifier, source locator, access date, limitation, confidence reason, correction state, and accountable handoff wherever a structured public claim review is introduced.

Examples must use public, synthetic, redacted, or explicitly authorized material only. Label self-reviews and conflicts of interest. Do not present a passing validator as an assessment of truth, compliance, safety, security, or user outcome.

Run the available quality check before opening a pull request:

```bash
python3 scripts/validate_claim_review.py examples/valid-public-claim-review.json
```

## Data, Claims, and Safety Boundaries

Do not include personal data, customer information, private analytics, internal monitoring records, credentials, API keys, tokens, passwords, raw security reports, or restricted source text. Cite public factual claims with original URLs and access dates. Respect source terms, robots directives, authentication boundaries, copyrights, and rate limits.

Do not use this repository to claim independent validation, certification, legal compliance, a system’s autonomy, performance, or customer success without specific supporting evidence and accountable review. Do not build automatic publication, outreach, deployment, or other external action into a contribution without an explicit human approval gate.

## Corrections and Security

Use an issue or discussion for a factual correction that can safely be described publicly. Identify the exact statement, current source, and requested change. A correction request is evidence intake, not an automatic endorsement or change.

Do not report a potential vulnerability publicly. Follow [SECURITY.md](SECURITY.md) instead.

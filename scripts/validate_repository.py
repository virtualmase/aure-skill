#!/usr/bin/env python3
"""Validate the public AURE Skill repository without third-party dependencies."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from check_accessibility import inspect as inspect_accessibility
from validate_claim_review import validate_claim_review
from validate_manual_accessibility_record import validate_manual_accessibility_record

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    errors: list[str] = []
    try:
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Cannot read catalog.json: {exc}", file=sys.stderr)
        return 1

    if catalog.get("schema_version") != 1:
        errors.append("catalog.schema_version must equal 1")
    skills = catalog.get("skills")
    if not isinstance(skills, list) or len(skills) != 1:
        errors.append("catalog.skills must contain exactly one standalone skill")
        skills = []

    expected_id = "aure-claim-research"
    for index, skill in enumerate(skills):
        location = f"catalog.skills[{index}]"
        if not isinstance(skill, dict):
            errors.append(f"{location} must be an object")
            continue
        if skill.get("id") != expected_id:
            errors.append(f"{location}.id must equal {expected_id}")
        for field in ("title", "summary", "path"):
            if not isinstance(skill.get(field), str) or not skill[field].strip():
                errors.append(f"{location}.{field} must be a non-empty string")
        skill_path = ROOT / str(skill.get("path", ""))
        if not skill_path.is_file():
            errors.append(f"{location}.path does not point to a file")
        else:
            skill_text = skill_path.read_text(encoding="utf-8")
            if not skill_text.startswith("---\n") or "\nname: aure-claim-research\n" not in skill_text or "\ndescription: " not in skill_text:
                errors.append(f"{location}.path must contain AURE skill YAML frontmatter")

    for required_path in (
        "README.md",
        "CONTRIBUTING.md",
        "SECURITY.md",
        "LICENSE",
        "COMMUNITY.md",
        "CHANGELOG.md",
        "docs/AURE-CHG-2026-0001.md",
        "docs/AURE-CHG-2026-0002.md",
        "docs/AURE-CHG-2026-0003.md",
        "docs/AURE-CHG-2026-0004.md",
        "references/automated-accessibility-check-scope.md",
        "references/manual-accessibility-testing-guide.md",
        "announcements/linkedin-and-x-template.md",
        "announcements/aure-skill-0.3.0-linkedin-and-x.md",
        "scripts/check_accessibility.py",
        "scripts/validate_manual_accessibility_record.py",
        "tests/test_manual_accessibility_record.py",
        "examples/accessibility-check-pass.html",
        "examples/aure-public-static-check-2026-08-27.json",
        "examples/custom-ux-claim-review.json",
        "examples/landing-page-ux-claim-review.json",
        "examples/technical-reference-ux-claim-review.json",
        "examples/valid-manual-accessibility-test-record.json",
        "skill/templates/public-claim-review.md",
        "skill/templates/manual-accessibility-test-record.md",
        "skill/templates/skill-change-record.md",
        "skill/references/live-market-research-2026-08-27.md",
    ):
        if not (ROOT / required_path).is_file():
            errors.append(f"required file missing: {required_path}")

    for example_name in ("valid-public-claim-review.json", "custom-ux-claim-review.json", "landing-page-ux-claim-review.json", "technical-reference-ux-claim-review.json"):
        try:
            example = json.loads((ROOT / "examples" / example_name).read_text(encoding="utf-8"))
            errors.extend(f"{example_name}: {error}" for error in validate_claim_review(example))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"could not validate {example_name}: {exc}")

    try:
        fixture = (ROOT / "examples" / "accessibility-check-pass.html").read_text(encoding="utf-8")
        findings = inspect_accessibility(fixture)
        if findings:
            errors.append(f"accessibility-check-pass.html produced {len(findings)} unexpected automated finding(s)")
    except OSError as exc:
        errors.append(f"could not validate accessibility checker fixture: {exc}")

    try:
        manual_record = json.loads((ROOT / "examples" / "valid-manual-accessibility-test-record.json").read_text(encoding="utf-8"))
        errors.extend(f"valid-manual-accessibility-test-record.json: {error}" for error in validate_manual_accessibility_record(manual_record))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"could not validate manual accessibility record example: {exc}")

    try:
        recorded_report = json.loads((ROOT / "examples" / "aure-public-static-check-2026-08-27.json").read_text(encoding="utf-8"))
        summary = recorded_report.get("summary", {})
        if recorded_report.get("automatic_scope") != "Static HTML checks only; not WCAG conformance certification.":
            errors.append("recorded static-check report must retain the non-conformance scope statement")
        if summary.get("errors") != 0 or summary.get("warnings") != 0 or summary.get("findings") != 0:
            errors.append("recorded static-check report must match the reviewed zero-finding static result")
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"could not validate recorded static-check report: {exc}")

    if errors:
        print("AURE Skill repository validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("AURE Skill repository validation passed: one catalogued skill, four validated claim-review examples, one validated manual record, one clean static fixture, one scoped live static-check record, and unit-tested manual-checklist validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

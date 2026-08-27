#!/usr/bin/env python3
"""Validate the public AURE Skill repository without third-party dependencies."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from validate_claim_review import validate_claim_review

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
        "skill/templates/public-claim-review.md",
        "skill/templates/skill-change-record.md",
        "skill/references/live-market-research-2026-08-27.md",
    ):
        if not (ROOT / required_path).is_file():
            errors.append(f"required file missing: {required_path}")

    try:
        example = json.loads((ROOT / "examples" / "valid-public-claim-review.json").read_text(encoding="utf-8"))
        errors.extend(f"example: {error}" for error in validate_claim_review(example))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"could not validate claim-review example: {exc}")

    if errors:
        print("AURE Skill repository validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("AURE Skill repository validation passed: one catalogued skill and one validated public example.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

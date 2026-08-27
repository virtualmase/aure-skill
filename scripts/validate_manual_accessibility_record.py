#!/usr/bin/env python3
"""Validate a structured AURE manual-accessibility test record without network access."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TEST_ID = re.compile(r"^AURE-AT-\d{4}-\d{4}$")
TASK_ID = re.compile(r"^AURE-TSK-\d{4}-\d{4}$")
FINDING_ID = re.compile(r"^AURE-AX-\d{4}-\d{4}$")
FORBIDDEN_KEYS = {"secret", "password", "token", "api_key", "apikey", "credential", "credentials", "private_key"}
CLASSIFICATIONS = {"public", "synthetic", "authorized"}
TASK_RESULTS = {"completed", "blocked", "concern", "not_tested"}
SEVERITIES = {"blocking", "significant", "needs_specialist_review"}
FINDING_STATUSES = {"open", "under_review", "fixed", "retested", "not_applicable"}
DECISIONS = {"release", "pause", "correct", "defer", "specialist_review"}


def add(errors: list[str], location: str, message: str) -> None:
    errors.append(f"{location}: {message}")


def require_text(value: Any, errors: list[str], location: str) -> None:
    if not isinstance(value, str) or not value.strip():
        add(errors, location, "must be a non-empty string")


def require_date(value: Any, errors: list[str], location: str) -> None:
    if not isinstance(value, str) or not DATE_PATTERN.fullmatch(value):
        add(errors, location, "must use YYYY-MM-DD")


def is_https_url(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme == "https" and bool(parsed.netloc)


def reject_sensitive_fields(value: Any, errors: list[str], location: str = "$") -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            if key.lower() in FORBIDDEN_KEYS:
                add(errors, f"{location}.{key}", "is a forbidden sensitive-data field")
            reject_sensitive_fields(child, errors, f"{location}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            reject_sensitive_fields(child, errors, f"{location}[{index}]")


def validate_manual_accessibility_record(record: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["$: record must be a JSON object"]

    reject_sensitive_fields(record, errors)
    if record.get("schema_version") != 1:
        add(errors, "$.schema_version", "must equal 1")
    if not isinstance(record.get("test_id"), str) or not TEST_ID.fullmatch(record["test_id"]):
        add(errors, "$.test_id", "must match AURE-AT-YYYY-NNNN")
    for field in ("property", "version_or_commit", "reviewer_role", "scope", "exclusions", "data_boundary"):
        require_text(record.get(field), errors, f"$.{field}")
    require_date(record.get("tested_on"), errors, "$.tested_on")
    if not is_https_url(record.get("target")):
        add(errors, "$.target", "must be a public HTTPS URL")
    if record.get("classification") not in CLASSIFICATIONS:
        add(errors, "$.classification", "must be public, synthetic, or authorized")
    if record.get("classification") != "public":
        add(errors, "$.classification", "must be public in a publicly distributable record")

    environments = record.get("environments")
    if not isinstance(environments, list) or not environments:
        add(errors, "$.environments", "must be a non-empty array")
        environments = []
    for index, environment in enumerate(environments):
        location = f"$.environments[{index}]"
        if not isinstance(environment, dict):
            add(errors, location, "must be an object")
            continue
        for field in ("device_os", "browser", "assistive_technology", "viewport_or_zoom", "input_method"):
            require_text(environment.get(field), errors, f"{location}.{field}")

    tasks = record.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        add(errors, "$.tasks", "must be a non-empty array")
        tasks = []
    task_ids: set[str] = set()
    blocked_or_concern = False
    for index, task in enumerate(tasks):
        location = f"$.tasks[{index}]"
        if not isinstance(task, dict):
            add(errors, location, "must be an object")
            continue
        task_id = task.get("id")
        if not isinstance(task_id, str) or not TASK_ID.fullmatch(task_id):
            add(errors, f"{location}.id", "must match AURE-TSK-YYYY-NNNN")
        elif task_id in task_ids:
            add(errors, f"{location}.id", f"duplicates task {task_id}")
        else:
            task_ids.add(task_id)
        for field in ("task", "steps", "evidence", "limitation_or_follow_up"):
            require_text(task.get(field), errors, f"{location}.{field}")
        if task.get("result") not in TASK_RESULTS:
            add(errors, f"{location}.result", "must be a recognized task result")
        elif task.get("result") in {"blocked", "concern"}:
            blocked_or_concern = True

    findings = record.get("findings")
    if not isinstance(findings, list):
        add(errors, "$.findings", "must be an array; use [] when no finding was recorded")
        findings = []
    finding_ids: set[str] = set()
    unresolved_material_finding = False
    for index, finding in enumerate(findings):
        location = f"$.findings[{index}]"
        if not isinstance(finding, dict):
            add(errors, location, "must be an object")
            continue
        finding_id = finding.get("id")
        if not isinstance(finding_id, str) or not FINDING_ID.fullmatch(finding_id):
            add(errors, f"{location}.id", "must match AURE-AX-YYYY-NNNN")
        elif finding_id in finding_ids:
            add(errors, f"{location}.id", f"duplicates finding {finding_id}")
        else:
            finding_ids.add(finding_id)
        for field in ("criterion_or_concern", "reproduction_steps", "observed_behavior", "owner", "required_action"):
            require_text(finding.get(field), errors, f"{location}.{field}")
        if finding.get("severity") not in SEVERITIES:
            add(errors, f"{location}.severity", "must be blocking, significant, or needs_specialist_review")
        if finding.get("status") not in FINDING_STATUSES:
            add(errors, f"{location}.status", "must be a recognized finding status")
        if finding.get("severity") in SEVERITIES and finding.get("status") in {"open", "under_review"}:
            unresolved_material_finding = True

    boundary = record.get("release_boundary")
    if not isinstance(boundary, dict):
        add(errors, "$.release_boundary", "must be an object")
        boundary = {}
    for field in ("retest_environment_or_date", "retest_result", "remaining_limitation", "pause_condition", "decision_owner"):
        require_text(boundary.get(field), errors, f"$.release_boundary.{field}")
    if boundary.get("decision") not in DECISIONS:
        add(errors, "$.release_boundary.decision", "must be a recognized release-boundary decision")
    if boundary.get("decision") == "release" and (unresolved_material_finding or blocked_or_concern):
        add(errors, "$.release_boundary.decision", "cannot be release while material findings or blocked/concern task results remain")

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate_manual_accessibility_record.py <record.json>", file=sys.stderr)
        return 2
    record_path = Path(sys.argv[1])
    try:
        record = json.loads(record_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"Record file not found: {record_path}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"Invalid JSON: {exc}", file=sys.stderr)
        return 1

    errors = validate_manual_accessibility_record(record)
    if errors:
        print("AURE manual accessibility record validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"AURE manual accessibility record validation passed: {record['test_id']} ({len(record['tasks'])} tasks; {len(record['findings'])} findings).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

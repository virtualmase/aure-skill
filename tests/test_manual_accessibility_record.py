from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from validate_manual_accessibility_record import validate_manual_accessibility_record  # noqa: E402


def valid_record() -> dict:
    return {
        "schema_version": 1,
        "test_id": "AURE-AT-2026-0001",
        "property": "Synthetic AURE public page",
        "target": "https://example.org/aure",
        "version_or_commit": "example-v1",
        "tested_on": "2026-08-27",
        "reviewer_role": "Accessibility reviewer role",
        "scope": "Keyboard-only claim-to-source journey on a public synthetic page",
        "exclusions": "No protected routes, sensitive data, real submissions, or third-party widgets.",
        "data_boundary": "Synthetic public test content only.",
        "classification": "public",
        "environments": [
            {
                "device_os": "Desktop Linux",
                "browser": "Chromium current",
                "assistive_technology": "Not used in this keyboard-only record",
                "viewport_or_zoom": "1280 by 800 at 100 percent zoom",
                "input_method": "Keyboard",
            }
        ],
        "tasks": [
            {
                "id": "AURE-TSK-2026-0001",
                "task": "Identify a public claim and open its cited source using keyboard navigation.",
                "steps": "Reload page, use Tab to reach the claim, activate its meaningful source link, and return.",
                "result": "completed",
                "evidence": "The keyboard focus remained visible and the named source link opened as expected in the synthetic fixture.",
                "limitation_or_follow_up": "This test does not assess screen-reader announcements, contrast, responsive layout, or a production service.",
            }
        ],
        "findings": [],
        "release_boundary": {
            "retest_environment_or_date": "Not applicable; no finding was recorded in this bounded fixture.",
            "retest_result": "No re-test required for the synthetic fixture.",
            "remaining_limitation": "Manual checks remain limited to one keyboard-only synthetic path.",
            "pause_condition": "Pause any broad accessibility claim if a later manual or automated test identifies a material barrier.",
            "decision_owner": "AURE maintainer role",
            "decision": "defer",
        },
    }


class ManualAccessibilityRecordValidatorTests(unittest.TestCase):
    def test_valid_bounded_record_passes(self) -> None:
        self.assertEqual(validate_manual_accessibility_record(valid_record()), [])

    def test_sensitive_field_is_rejected(self) -> None:
        record = valid_record()
        record["token"] = "not-permitted"
        errors = validate_manual_accessibility_record(record)
        self.assertTrue(any("forbidden sensitive-data field" in error for error in errors))

    def test_release_is_rejected_when_task_is_blocked(self) -> None:
        record = valid_record()
        record["tasks"][0]["result"] = "blocked"
        record["release_boundary"]["decision"] = "release"
        errors = validate_manual_accessibility_record(record)
        self.assertTrue(any("cannot be release" in error for error in errors))

    def test_release_is_rejected_when_material_finding_is_open(self) -> None:
        record = valid_record()
        record["findings"] = [
            {
                "id": "AURE-AX-2026-0001",
                "criterion_or_concern": "2.1.1 Keyboard",
                "severity": "blocking",
                "reproduction_steps": "Tab to the custom control and press Enter.",
                "observed_behavior": "The action requires a pointer.",
                "owner": "AURE maintainer role",
                "required_action": "Provide a keyboard-operable equivalent and re-test.",
                "status": "open",
            }
        ]
        record["release_boundary"]["decision"] = "release"
        errors = validate_manual_accessibility_record(record)
        self.assertTrue(any("cannot be release" in error for error in errors))

    def test_duplicate_task_ids_are_rejected(self) -> None:
        record = valid_record()
        duplicate = copy.deepcopy(record["tasks"][0])
        duplicate["task"] = "Repeat the focused keyboard journey."
        record["tasks"].append(duplicate)
        errors = validate_manual_accessibility_record(record)
        self.assertTrue(any("duplicates task" in error for error in errors))

    def test_public_https_target_is_required(self) -> None:
        record = valid_record()
        record["target"] = "http://example.org/aure"
        errors = validate_manual_accessibility_record(record)
        self.assertTrue(any("public HTTPS URL" in error for error in errors))


if __name__ == "__main__":
    unittest.main()

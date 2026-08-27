#!/usr/bin/env python3
"""Validate an AURE public-claim review without remote network access."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")
REVIEW_ID = re.compile(r"^AURE-REV-\d{4}-\d{4}$")
EVIDENCE_ID = re.compile(r"^AURE-EVD-\d{4}-\d{4}$")
CLAIM_ID = re.compile(r"^AURE-CLM-\d{4}-\d{4}$")
FORBIDDEN_KEYS = {"secret", "password", "token", "api_key", "apikey", "credential", "credentials", "private_key"}
CLAIM_STATES = {"supported", "partially_supported", "not_assessable", "contradicted_or_risk", "needs_owner_review"}
CONFIDENCE = {"high", "moderate", "low"}
CORRECTION_STATES = {"not_requested", "open", "under_review", "resolved", "declined_with_reason"}
EVIDENCE_TIERS = {"direct_observation", "primary", "standard", "independent_research", "secondary"}
CLASSIFICATIONS = {"public", "internal", "restricted", "secret"}


def add(errors: list[str], location: str, message: str) -> None:
    errors.append(f"{location}: {message}")


def nonempty(value: Any, errors: list[str], location: str) -> None:
    if value is None or (isinstance(value, str) and not value.strip()):
        add(errors, location, "is required")


def date(value: Any, errors: list[str], location: str) -> None:
    if not isinstance(value, str) or not DATE_PATTERN.fullmatch(value):
        add(errors, location, "must use YYYY-MM-DD")


def forbidden_keys(value: Any, errors: list[str], location: str = "$") -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            if key.lower() in FORBIDDEN_KEYS:
                add(errors, f"{location}.{key}", "is a forbidden sensitive-data field")
            forbidden_keys(child, errors, f"{location}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            forbidden_keys(child, errors, f"{location}[{index}]")


def public_https_url(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme == "https" and bool(parsed.netloc)


def validate_claim_review(review: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(review, dict):
        return ["$: review must be a JSON object"]

    forbidden_keys(review, errors)
    if review.get("schema_version") != 1:
        add(errors, "$.schema_version", "must equal 1")
    if not isinstance(review.get("review_id"), str) or not REVIEW_ID.fullmatch(review["review_id"]):
        add(errors, "$.review_id", "must match AURE-REV-YYYY-NNNN")
    for field in ("property", "scope", "reviewer_role"):
        nonempty(review.get(field), errors, f"$.{field}")
    date(review.get("reviewed_at"), errors, "$.reviewed_at")
    if review.get("scope") != "public_claim_review":
        add(errors, "$.scope", "must equal public_claim_review")

    sources = review.get("sources")
    if not isinstance(sources, list) or not sources:
        add(errors, "$.sources", "must be a non-empty array")
        sources = []
    source_ids: set[str] = set()
    for index, source in enumerate(sources):
        location = f"$.sources[{index}]"
        if not isinstance(source, dict):
            add(errors, location, "must be an object")
            continue
        source_id = source.get("id")
        if not isinstance(source_id, str) or not EVIDENCE_ID.fullmatch(source_id):
            add(errors, f"{location}.id", "must match AURE-EVD-YYYY-NNNN")
        elif source_id in source_ids:
            add(errors, f"{location}.id", f"duplicates source {source_id}")
        else:
            source_ids.add(source_id)
        if not public_https_url(source.get("locator")):
            add(errors, f"{location}.locator", "must be a public HTTPS URL")
        for field in ("publisher", "source_type", "observation", "limitation"):
            nonempty(source.get(field), errors, f"{location}.{field}")
        date(source.get("accessed_on"), errors, f"{location}.accessed_on")
        if source.get("evidence_tier") not in EVIDENCE_TIERS:
            add(errors, f"{location}.evidence_tier", "must be a recognized evidence tier")
        if source.get("classification") not in CLASSIFICATIONS:
            add(errors, f"{location}.classification", "must be a recognized classification")
        if source.get("classification") != "public":
            add(errors, f"{location}.classification", "must be public in a public claim review")

    claims = review.get("claims")
    if not isinstance(claims, list) or not claims:
        add(errors, "$.claims", "must be a non-empty array")
        claims = []
    claim_ids: set[str] = set()
    for index, claim in enumerate(claims):
        location = f"$.claims[{index}]"
        if not isinstance(claim, dict):
            add(errors, location, "must be an object")
            continue
        claim_id = claim.get("id")
        if not isinstance(claim_id, str) or not CLAIM_ID.fullmatch(claim_id):
            add(errors, f"{location}.id", "must match AURE-CLM-YYYY-NNNN")
        elif claim_id in claim_ids:
            add(errors, f"{location}.id", f"duplicates claim {claim_id}")
        else:
            claim_ids.add(claim_id)
        for field in ("statement", "confidence_reason", "owner"):
            nonempty(claim.get(field), errors, f"{location}.{field}")
        if claim.get("state") not in CLAIM_STATES:
            add(errors, f"{location}.state", "must be a recognized AURE claim state")
        if claim.get("confidence") not in CONFIDENCE:
            add(errors, f"{location}.confidence", "must be high, moderate, or low")
        if claim.get("correction_status") not in CORRECTION_STATES:
            add(errors, f"{location}.correction_status", "must be a recognized correction status")
        evidence_ids = claim.get("evidence_ids")
        if not isinstance(evidence_ids, list) or not evidence_ids:
            add(errors, f"{location}.evidence_ids", "must be a non-empty array")
        else:
            for evidence_id in evidence_ids:
                if evidence_id not in source_ids:
                    add(errors, f"{location}.evidence_ids", f"references unknown evidence {evidence_id}")

    handoff = review.get("handoff")
    if not isinstance(handoff, dict):
        add(errors, "$.handoff", "must be an object")
    else:
        for field in ("next_action", "owner", "monitor", "pause_condition", "rollback_or_containment"):
            nonempty(handoff.get(field), errors, f"$.handoff.{field}")
        date(handoff.get("next_review_on"), errors, "$.handoff.next_review_on")

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate_claim_review.py <review.json>", file=sys.stderr)
        return 2
    review_path = Path(sys.argv[1])
    try:
        review = json.loads(review_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"Review file not found: {review_path}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"Invalid JSON: {exc}", file=sys.stderr)
        return 1

    errors = validate_claim_review(review)
    if errors:
        print("AURE claim-review validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"AURE claim-review validation passed: {review['review_id']} ({len(review['sources'])} sources; {len(review['claims'])} claims).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

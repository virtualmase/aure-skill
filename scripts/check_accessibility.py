#!/usr/bin/env python3
"""Run bounded, static WCAG 2.2-oriented checks against one URL or local HTML file.

This tool finds a limited set of machine-detectable issues. It does not certify
WCAG conformance or replace manual testing with keyboard, assistive technology,
zoom/reflow, contrast, motion, and representative users.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import urlparse
from urllib.request import Request, urlopen

VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
NAMED_CONTROLS = {"button", "select", "textarea"}
IGNORED_INPUT_TYPES = {"hidden", "button", "submit", "reset", "image"}


@dataclass
class Node:
    tag: str
    attrs: dict[str, str]
    line: int
    parent: "Node | None" = None
    text: str = ""
    children: list["Node"] | None = None

    def __post_init__(self) -> None:
        if self.children is None:
            self.children = []


@dataclass
class Finding:
    level: str
    criterion: str
    message: str
    element: str
    line: int


class DocumentParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.nodes: list[Node] = []
        self.stack: list[Node] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        normal_attrs = {key.lower(): (value or "") for key, value in attrs}
        parent = self.stack[-1] if self.stack else None
        node = Node(tag.lower(), normal_attrs, self.getpos()[0], parent)
        self.nodes.append(node)
        if parent:
            parent.children.append(node)
        if node.tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if tag.lower() not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                return

    def handle_data(self, data: str) -> None:
        for node in self.stack:
            node.text += data


def text_value(node: Node) -> str:
    return " ".join(node.text.split())


def descendants(node: Node) -> list[Node]:
    result: list[Node] = []
    for child in node.children or []:
        result.append(child)
        result.extend(descendants(child))
    return result


def has_accessible_name(node: Node, label_for: set[str]) -> bool:
    attrs = node.attrs
    if attrs.get("aria-label", "").strip() or attrs.get("aria-labelledby", "").strip() or attrs.get("title", "").strip():
        return True
    if node.tag == "input" and attrs.get("type", "text").lower() in {"submit", "reset", "button"} and attrs.get("value", "").strip():
        return True
    if attrs.get("id", "") in label_for:
        return True
    parent = node.parent
    while parent:
        if parent.tag == "label":
            return True
        parent = parent.parent
    if text_value(node):
        return True
    return any(child.tag == "img" and child.attrs.get("alt", "").strip() for child in descendants(node))


def add(findings: list[Finding], level: str, criterion: str, message: str, node: Node) -> None:
    findings.append(Finding(level, criterion, message, f"<{node.tag}>", node.line))


def inspect(html: str) -> list[Finding]:
    parser = DocumentParser()
    parser.feed(html)
    parser.close()
    findings: list[Finding] = []
    nodes = parser.nodes
    labels_for = {node.attrs["for"] for node in nodes if node.tag == "label" and node.attrs.get("for", "").strip()}

    html_nodes = [node for node in nodes if node.tag == "html"]
    if not html_nodes or not html_nodes[0].attrs.get("lang", "").strip():
        anchor = html_nodes[0] if html_nodes else Node("document", {}, 1)
        add(findings, "error", "3.1.1 Language of Page", "Document language is missing from the <html> element.", anchor)

    titles = [node for node in nodes if node.tag == "title" and text_value(node)]
    if not titles:
        add(findings, "error", "2.4.2 Page Titled", "Document has no non-empty <title> element.", Node("document", {}, 1))

    ids: dict[str, Node] = {}
    previous_heading = 0
    for node in nodes:
        attrs = node.attrs
        node_id = attrs.get("id", "").strip()
        if node_id:
            if node_id in ids:
                add(findings, "warning", "Markup diagnostic", f"Duplicate id '{node_id}' may make references ambiguous.", node)
            else:
                ids[node_id] = node

        if node.tag in {"img", "area"} or (node.tag == "input" and attrs.get("type", "").lower() == "image"):
            if "alt" not in attrs:
                add(findings, "error", "1.1.1 Non-text Content", "Non-text content is missing an alt text alternative; decorative content should use an intentional empty alt.", node)

        if node.tag in NAMED_CONTROLS or (node.tag == "input" and attrs.get("type", "text").lower() not in IGNORED_INPUT_TYPES):
            if not has_accessible_name(node, labels_for):
                add(findings, "error", "3.3.2 Labels or Instructions; 4.1.2 Name, Role, Value", "Form control has no detectable label or accessible name.", node)

        if node.tag in {"a", "button"}:
            if node.tag == "a" and not attrs.get("href", "").strip():
                add(findings, "warning", "2.4.4 Link Purpose", "Link-like element has no href; verify it has a valid interactive role and keyboard behavior.", node)
            if not has_accessible_name(node, labels_for):
                add(findings, "error", "2.4.4 Link Purpose; 4.1.2 Name, Role, Value", "Interactive element has no detectable accessible name.", node)

        if node.tag == "iframe" and not attrs.get("title", "").strip():
            add(findings, "error", "4.1.2 Name, Role, Value", "Iframe is missing a descriptive title.", node)

        if node.tag == "meta" and attrs.get("name", "").lower() == "viewport":
            content = attrs.get("content", "").lower().replace(" ", "")
            if "user-scalable=no" in content or "maximum-scale=1" in content:
                add(findings, "warning", "1.4.4 Resize Text", "Viewport configuration may restrict user zoom; verify users can resize text and zoom content.", node)
        if node.tag == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
            add(findings, "warning", "2.2.1 Timing Adjustable", "Automatic refresh detected; verify users can control or avoid the time limit.", node)

        if node.tag.startswith("h") and len(node.tag) == 2 and node.tag[1].isdigit():
            level = int(node.tag[1])
            if not text_value(node):
                add(findings, "warning", "2.4.6 Headings and Labels", "Heading is empty; verify the document outline conveys structure.", node)
            if previous_heading and level > previous_heading + 1:
                add(findings, "warning", "2.4.6 Headings and Labels", f"Heading level jumps from h{previous_heading} to h{level}; review the document structure.", node)
            previous_heading = level

        tabindex = attrs.get("tabindex", "").strip()
        if tabindex and tabindex.lstrip("+-").isdigit() and int(tabindex) > 0:
            add(findings, "warning", "2.4.3 Focus Order", "Positive tabindex can create an unexpected focus order; verify keyboard navigation manually.", node)

        if "onmouseover" in attrs and "onfocus" not in attrs:
            add(findings, "warning", "2.1.1 Keyboard", "Mouse-over behavior has no corresponding focus handler in static markup; verify keyboard equivalence manually.", node)

    return findings


def load_target(target: str, timeout: int) -> tuple[str, str]:
    parsed = urlparse(target)
    if parsed.scheme in {"http", "https"}:
        request = Request(target, headers={"User-Agent": "AURE-Accessibility-Checker/0.2 (+https://github.com/virtualmase/aure-skill)"})
        with urlopen(request, timeout=timeout) as response:  # noqa: S310 - explicit user-provided public URL
            charset = response.headers.get_content_charset() or "utf-8"
            return response.read().decode(charset, errors="replace"), target
    path = Path(target)
    return path.read_text(encoding="utf-8"), str(path)


def main() -> int:
    argument_parser = argparse.ArgumentParser(description="Run bounded WCAG 2.2-oriented static accessibility checks against one URL or HTML file.")
    argument_parser.add_argument("target", help="HTTPS URL or local HTML file to inspect")
    argument_parser.add_argument("--timeout", type=int, default=15, help="Network timeout in seconds for URL targets (default: 15)")
    argument_parser.add_argument("--json-out", metavar="PATH", help="Write the full report as JSON")
    args = argument_parser.parse_args()

    try:
        html, locator = load_target(args.target, args.timeout)
    except Exception as exc:  # input and network errors must be reported to the user, not hidden
        print(f"Could not load target: {exc}", file=sys.stderr)
        return 2

    findings = inspect(html)
    errors = [finding for finding in findings if finding.level == "error"]
    warnings = [finding for finding in findings if finding.level == "warning"]
    report: dict[str, Any] = {
        "tool": "AURE accessibility checker",
        "version": "0.2.0",
        "target": locator,
        "automatic_scope": "Static HTML checks only; not WCAG conformance certification.",
        "manual_checks_required": [
            "keyboard interaction and focus visibility",
            "screen-reader behavior and dynamic updates",
            "color contrast, zoom/reflow, target size, motion, and time limits",
            "interactive error recovery and task completion with representative users",
        ],
        "summary": {"errors": len(errors), "warnings": len(warnings), "findings": len(findings)},
        "findings": [asdict(finding) for finding in findings],
    }

    if args.json_out:
        Path(args.json_out).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(f"AURE accessibility check: {locator}")
    print(f"Automatic findings: {len(errors)} error(s), {len(warnings)} warning(s).")
    for finding in findings:
        print(f"- {finding.level.upper()} {finding.criterion} at line {finding.line} {finding.element}: {finding.message}")
    print("Result is a static issue-finding report, not a WCAG 2.2 conformance claim. Complete the listed manual checks before making an accessibility assertion.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

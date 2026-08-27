# Automated Accessibility Check Scope

`check_accessibility.py` is a deliberately limited, static HTML issue-finding tool. It can help teams catch a subset of issues early, but it cannot determine WCAG 2.2 conformance, evaluate rendered styles reliably, inspect JavaScript behavior, or substitute for testing with people.

> A zero-finding report means only that the tool did not detect one of its bounded static patterns in the retrieved HTML. It is not an accessibility approval, score, certification, or release authorization.

## Automatically Inspected Signals

| Static signal | WCAG 2.2 reference | Checker behavior | Required interpretation |
|---|---|---|---|
| Document `lang` attribute | [3.1.1 Language of Page](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html) | Error when the root `<html>` element lacks a non-empty `lang`. | Verify language changes within content separately. |
| Non-empty page title | [2.4.2 Page Titled](https://www.w3.org/WAI/WCAG22/Understanding/page-titled.html) | Error when no non-empty `<title>` appears in the retrieved HTML. | Verify that the title describes the page purpose and changes meaningfully by route. |
| Image/control text alternative presence | [1.1.1 Non-text Content](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html) | Error when an `img`, `area`, or image input lacks an `alt` attribute. | Verify that each alternative is appropriate; an empty `alt` is valid only for genuinely decorative content. |
| Detectable control name or label | [3.3.2 Labels or Instructions](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html), [4.1.2 Name, Role, Value](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html) | Error when common form controls lack a detectable label, text, or ARIA/title name. | Test programmatic name, instructions, error messages, and dynamic state with assistive technology. |
| Detectable link/button name | [2.4.4 Link Purpose](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html), [4.1.2 Name, Role, Value](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html) | Error when common links/buttons lack a detectable accessible name; warning for an anchor without `href`. | Verify purpose in context and keyboard operation. |
| Iframe title | [4.1.2 Name, Role, Value](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html) | Error when an `iframe` lacks a descriptive `title`. | Verify that the title distinguishes the frame meaningfully. |
| Zoom-restricting viewport signal | [1.4.4 Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) | Warning for selected `user-scalable=no` or `maximum-scale=1` patterns. | Test actual zoom, text resizing, and responsive behavior. |
| Automatic refresh | [2.2.1 Timing Adjustable](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html) | Warning for static meta refresh. | Determine whether the timing requirement applies and whether the user has adequate control. |
| Positive `tabindex` | [2.4.3 Focus Order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html) | Warning for positive values. | Test the full focus order and visible focus in a rendered interface. |
| Heading anomalies | [2.4.6 Headings and Labels](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels.html) | Warning for empty headings or level jumps. | Review the real heading hierarchy and content relationships. |

## Manual Checks Required Before Any Accessibility Statement

| Area | Why it remains manual or requires specialized tools |
|---|---|
| Keyboard-only task completion and focus visibility | Static markup cannot prove event behavior, modal handling, custom widgets, escape routes, or visible focus. |
| Screen-reader behavior and dynamic status changes | Browser/assistive-technology combinations expose semantic and live-region behavior only at runtime. |
| Contrast, non-text contrast, visual presentation, target size, and spacing | Computed styles, images, state changes, environment, zoom, and layout determine these requirements. |
| Reflow, resize, orientation, and narrow-screen operation | Viewport and responsive behavior must be examined in rendered contexts. |
| Motion, animation, time limits, and distraction | Scripted and user-controlled behavior must be observed while interacting. |
| Forms, error prevention, error recovery, authentication, and task success | Requirements depend on the actual transaction, instructions, validation behavior, and user context. |
| Representative user testing | Automated checks cannot establish comprehension, discoverability, trust calibration, or end-to-end experience quality. |

## Use Procedure

Run the checker only against local files or public URLs that the reviewer is permitted to retrieve. Save the report with the review date and target. Triage each finding against the actual interface and applicable WCAG 2.2 success criterion. Do not mark a finding fixed merely because a scanner no longer reports it.

If a static error is found, correct or formally retain it with an accountable owner and reason. If the review includes consequential user journeys, payments, authentication, sensitive information, or regulated contexts, obtain the relevant specialist review before release.

## Reference

[1]: https://www.w3.org/WAI/WCAG22/quickref/ "W3C: How to Meet WCAG 2.2 (Quick Reference)"

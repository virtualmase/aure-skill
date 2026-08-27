# Manual Accessibility Testing Guide

## Purpose and Boundary

Use this guide after the AURE static checker or whenever a public claim, review, landing page, or AI interface changes materially. Manual testing evaluates what static inspection cannot: the rendered interface, interaction behavior, assistive-technology experience, comprehension, error recovery, and a user’s ability to complete a meaningful task.

> A completed checklist, a successful assistive-technology session, or a zero-finding automated report is evidence for the checks actually performed. It is not a blanket WCAG 2.2 conformance statement, certification, or release approval.

Apply the relevant WCAG 2.2 success criteria to the actual context. The W3C Quick Reference provides the canonical criteria and linked understanding material. [1] If the work is subject to a legal, contractual, safety, procurement, or regulated obligation, obtain the applicable qualified review; this guide is not legal advice.

## 1. Define the Test Before Opening the Page

Choose a bounded user journey. For an AURE public surface, a meaningful journey is:

```text
arrive at the landing page → identify one claim → find its source → understand the limitation → identify the next responsible action or correction route
```

Record the target URL, route, environment, viewport, browser, assistive technology, test date, change version, reviewer, and intended task. Use `skill/templates/manual-accessibility-test-record.md`. State exclusions explicitly: for example, an unauthenticated landing-page review does not evaluate protected controls or a payment flow.

| Preparation item | Minimum action |
|---|---|
| Baseline | Run the bounded static checker and preserve the report. Treat it as a triage aid only. |
| Scope | Name the route, task, user state, device/browser, and assistive technology to be checked. |
| Data boundary | Use synthetic, public, or explicitly authorized data. Do not record personal information, credentials, customer information, or protected screen content. |
| Reviewer | Name a human reviewer and any specialist needed for the context. Disclose a self-review conflict. |
| Pass/concern rule | Define the expected task result and the condition that pauses a release or claim. |
| Evidence | Capture minimal reproducible notes: URL, timestamp, browser/AT, step, observed result, and related criterion. |

## 2. Keyboard-Only Review

Disconnect the mouse or keep hands off it. Start at the browser address bar and press `Tab` through the complete journey. Use `Shift+Tab`, `Enter`, `Space`, arrow keys, and `Escape` where appropriate. Do not assume a mouse-visible control is keyboard-operable.

| Check | Procedure | Record a concern when |
|---|---|---|
| Entry and skip route | Reload and press `Tab` once or twice. Identify the first focused item and any skip mechanism. | Focus is absent, hidden, trapped, or forces a long repeated navigation path without a reasonable bypass. |
| Focus visibility | Tab through each interactive item at normal zoom and increased zoom. | The visible focus indicator is missing, obscured, too subtle to identify, or covered by sticky content. |
| Focus order | Follow the journey in DOM/tab order, then reverse with `Shift+Tab`. | Order is surprising, skips a required control, enters off-screen content, or differs from the visual/task order in a confusing way. |
| Native controls | Operate links, buttons, details, forms, menus, dialogs, accordions, tabs, and custom widgets. | An action requires a pointer, uses nonstandard keys without instruction, or lacks a keyboard exit. |
| Dialogs and overlays | Open and close every dialog, menu, tooltip, and modal. Check initial focus, containment, and return focus. | Focus escapes behind an open modal, gets trapped without an exit, or returns to an unrelated point after close. |
| Dynamic controls | Trigger status changes, filtering, loading, validation, pagination, and expanded content. | A keyboard user cannot discover the state change, continue, recover, or identify new focus. |

Record the exact control name, step, key pressed, and observed result. Do not call a route “keyboard accessible” unless the scoped task completes without a mouse and with understandable focus movement.

## 3. Screen-Reader Review

Use at least one current desktop screen reader appropriate to the platform, such as NVDA with a supported Windows browser or VoiceOver with Safari. Where the audience or risk warrants it, test more than one browser/screen-reader combination. Check with browser zoom and without relying on the visual display.

Begin by reading the page title, language, headings, landmarks, and links. Then perform the same scoped user journey from start to finish.

| Check | Expected observation | Record a concern when |
|---|---|---|
| Page identity | The title and main heading communicate the page or task. | The page is ambiguous, titled generically, or heading structure prevents efficient orientation. |
| Landmarks and headings | Main regions and meaningful heading levels allow navigation to the relevant claim, source, limitation, and correction path. | Landmarks are absent/misleading, headings are decorative or skipped, or the review path cannot be found efficiently. |
| Names and states | Controls announce a meaningful name, role, current state, required status, and value where relevant. | A control is announced as unlabeled, generic, incorrect, or with a state different from the visible interface. |
| Images and icons | Informative visuals convey equivalent meaning; decorative visuals do not create distracting announcements. | The alternative is missing, filename-like, redundant, misleading, or hides material information. |
| Links and sources | A source link has meaningful text that identifies what it opens and is adjacent to the relevant claim. | Links are repeated generic labels, source context is unclear, or the user cannot relate source to claim. |
| Dynamic updates | Errors, validation results, status changes, and newly revealed content are announced at the appropriate moment. | Important updates are silent, repeated excessively, interrupting without reason, or announced before usable content is available. |
| Forms and recovery | Labels, instructions, errors, and correction steps are announced and usable. | The user cannot identify the error, locate the affected field, correct it, or determine whether submission succeeded. |

Do not transcribe private screen-reader speech, account data, or protected content into public records. Record only the minimal behavior needed to reproduce the accessibility concern.

## 4. Visual, Zoom, Reflow, and Responsive Review

Check the route at ordinary desktop size, narrow mobile width, 200% browser zoom, and at a narrow CSS-pixel viewport sufficient to expose responsive behavior. Test both portrait and landscape when the audience uses mobile devices. The exact combination depends on the interface and criterion; do not treat a single viewport as universal evidence.

| Check | Procedure | Record a concern when |
|---|---|---|
| Text and layout resize | Increase browser zoom and text size; examine content, navigation, forms, and overlays. | Content overlaps, disappears, clips, requires unexpected horizontal scrolling, or loses task-critical controls. |
| Reflow | Reduce viewport width and complete the same task. | Reading order, labels, error messages, claims, sources, or correction routes become inaccessible or unusable. |
| Contrast and non-text contrast | Use a contrast analyzer on normal, hover, focus, selected, disabled, and error states; inspect icons, controls, outlines, and graphical information. | Text, focus indicator, icon, boundary, or status meaning is not visually distinguishable in the actual rendered state. |
| Color independence | Inspect warnings, claim states, required inputs, charts, and control states. | Color is the only method used to convey a material distinction. |
| Target size and spacing | Use pointer and touch-style interaction at narrow width and high zoom. | Controls are difficult to select independently, overlap, or have insufficient separation for the intended task. |
| Content readability | Read key claims, limits, sources, and calls to action at normal and increased text size. | Dense language, low contrast, clipped content, or visual hierarchy obscures the next responsible action. |

Record the measurement tool, state, foreground/background colors, target element, and viewport when reporting a contrast or visual concern. Avoid estimating ratios by eye.

## 5. Motion, Timing, and Interruptions

Trigger animations, auto-updating content, carousels, notifications, timers, and media. Look for a visible way to pause, stop, hide, extend, or avoid motion/timing where the applicable criterion requires it. Check `prefers-reduced-motion` behavior when the interface has nonessential motion.

| Check | Record a concern when |
|---|---|
| Auto-advance or refresh | Content changes before the user can read or control it, or a pause/extension route is absent where needed. |
| Animation and movement | Essential information depends on motion, movement distracts from the task, or a reduced-motion preference is ignored for nonessential animation. |
| Notifications and alerts | Messages interrupt a task, disappear before they can be read, or lack an understandable action/recovery path. |
| Media | Captions, transcripts, audio description, controls, and autoplay behavior prevent equivalent access to material content. |

## 6. Forms, Errors, Authentication, and Sensitive Actions

For each permitted journey, test valid input, invalid input, missing required input, correction, cancellation, timeout, and resubmission. Use synthetic data. Never place real credentials, financial information, or personal data in screenshots, examples, or public test records.

Check that instructions appear before a user needs them, errors identify the affected field and explain how to correct it, focus moves predictably when appropriate, and success/failure states are clearly communicated visually and programmatically. For consequential actions, verify the ability to review, correct, confirm, or reverse as appropriate to the context; escalate to a qualified reviewer when the task could cause legal, financial, safety, privacy, or contractual harm.

## 7. AURE Claim, Source, Limitation, and Correction Journey

Test the trust-critical AURE path as a user task, not only as content review.

| Task step | Verify manually |
|---|---|
| Identify the claim | The claim is framed narrowly and not confused with a score, certification, approval, or outcome. |
| Inspect supporting source | A meaningful source label appears near the claim; the link destination is understandable and opens safely. |
| Understand limitation | A plain-language limit states what the evidence does not establish and is visible before a user is likely to over-rely on the claim. |
| Find a responsible next action | The interface identifies correction, further evidence, owner review, or a stop without implying autonomous action. |
| Submit or locate correction path | The correction route is keyboard-operable, labeled, accessible to assistive technology, and does not promise automatic endorsement or change. |

If any step fails, do not let a claim state or polished visual design conceal the gap. Record the concern as `needs_owner_review` or `contradicted_or_risk` when appropriate, link the minimal evidence, and route it to the accountable owner.

## 8. Triage, Re-test, and Release Decision

Classify each finding by user impact, affected task, reproducibility, confidence, WCAG reference where applicable, owner, and proposed next action. Prioritize task-blocking and information-loss issues before aesthetic preference. Preserve screenshots only when permitted and redact private content.

| Finding state | Required action |
|---|---|
| Blocking or material barrier | Pause the affected release/claim or provide an equivalent accessible path; assign an owner and re-test before close. |
| Significant concern | Record a bounded remediation, due date, and regression test; do not conceal it with a broad conformance statement. |
| Needs specialist review | Keep the issue open and escalate to accessibility, security, privacy, legal, or domain reviewers as appropriate. |
| Fixed and re-tested | Record the prior behavior, changed version, test environment, re-test result, and remaining limitation. |
| Not applicable | Record the relevant task/context and why the criterion does not apply. Do not use “not applicable” to avoid a difficult test. |

A release owner—not the checklist, an automated tool, or an AI assistant—decides whether the remaining known issues are acceptable for the specific scope. Preserve the test record and any change record; do not rewrite historical findings to create a cleaner narrative.

## References

[1]: https://www.w3.org/WAI/WCAG22/quickref/ "W3C: How to Meet WCAG 2.2 (Quick Reference)"

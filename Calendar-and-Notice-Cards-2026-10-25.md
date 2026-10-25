# Shared calendar and notice cards — 2026-10-25

The user requested airline-style start/end selection in one calendar, reused throughout the interface. Two notice-feed options were proposed: a horizontal ticker and rotating cards; the user selected rotating cards with two or three notices visible.

## Calendar

A shared progressive component enhances native date/datetime fields and resolves known start/end names within the same form. It covers change windows, freezes, delegation, log filters, sprints, work-item dates, releases and contracts. Install/warranty/target/other unrelated dates remain single selections. Original names, values, required/min/max/step constraints, editable typing, server validation and timezone conversion remain intact. No schema or API change is needed.

One modal provides month/year navigation, range highlighting, start/end stages, optional time fields and Apply/Cancel. Draft selections do not alter original inputs until validated. Invalid ranges retain original values. Reverse-order and same-day dates are supported. Arrows, Home/End, PageUp/PageDown, year jumps with month-end/leap-day clamping, Escape and focus return work. Readonly/disabled inputs remain unchanged, dynamically inserted filters are enhanced, and native inputs remain the no-JavaScript fallback. Unexpected action failures log a sanitized diagnostic, show accessible feedback and restore native behavior. The protected component reference includes single-date and range samples. Original inputs also support manually typed open-ended filters.

## Notice cards

Three cards appear on wide screens, two on tablet widths and one on phones. A 128px minimum height keeps short notices compact and can grow for content. Hidden cards reserve the largest height to prevent shifts. Existing published service issues appear first, followed by authorized freeze/planned-work notices. No new publication or permission scope is introduced; planned work retains its potential-impact wording.

Rotation advances every eight seconds only if items exceed visible slots. Pause, previous/next, hover/focus/hidden-document suspension, reduced-motion defaults and manual-only polite announcements remain available. Without JavaScript, the first card and View all remain usable. Calendar/card behavior and styles are maintained in `design_system/`; deterministic generation and pytest protect runtime assets from drift.

## Validation

Five calendar browser scenarios pass: four desktop/dark/mobile/touch layouts plus eight real form families. They exercise a CSRF-protected freeze save with Asia/Tokyo-to-UTC persistence, leap-day/cross-month/reverse/same-day selection, min bounds, invalid-time atomicity, required clearing, Escape/focus return, dynamic fields, keyboard operation, axe checks and injected failure recovery. Five employee/admin Home scenarios verify card counts, rotation, pause/hover/focus, reduced motion, stable height, no overflow, links and suppressing rotation when all cards fit. Eight broader interface scenarios passed: 56 cross-module page/layout combinations and 16 conditional dashboard states. Forty-two functional regressions passed. Syntax, generated-output checks, Ruff, whitespace and Helm lint passed. Screenshots use synthetic local records.

## Local MicroK8s acceptance

Accepted as Helm **255**, image digest `sha256:c10199abb1d21ac087286c75796943f8ca99a5fa1d85288ad0c13ce641aab9c8`. The first healthy rollout (254) was rolled forward for the final month-end/year-jump keyboard correction, with another fresh restore-tested backup before that upgrade.

Final backup `serviceops-20261024T164044Z.dump` restored successfully with 183 tables, 490 tickets, 50 work items, four projects and schema `20261023_0143`. All four deployments are ready; migration completed; health/readiness return 200; the retained Helm test succeeded; public Cloudflare Access returns 302. Complete logs from all five current application containers contain no ERROR/CRITICAL/traceback entries. Six bound PVC identities and role/group assignment hashes are unchanged.

Twenty-six runtime source hashes match the workspace, and six served CSS/JavaScript files match on-disk bytes. The generated-interface check also passed inside the deployed pod. Read-only Home/status rendering passed for requester, agent, manager and admin; the admin reference renders its calendar examples. Public authenticated browser SSO was not repeated.

[Machine-readable acceptance](docs/evidence/20261025-calendar-cards/acceptance.json). Synthetic calendar screenshots: [desktop](docs/evidence/20261025-calendar-cards/range-1440-light.png), [dark](docs/evidence/20261025-calendar-cards/range-1280-dark.png), [phone](docs/evidence/20261025-calendar-cards/range-390-light.png), [tablet](docs/evidence/20261025-calendar-cards/range-768-dark.png). Synthetic notice-card layouts: [three cards](docs/evidence/20261025-calendar-cards/notice-cards-admin-1440.png), [two cards](docs/evidence/20261025-calendar-cards/notice-cards-admin-768.png), [one card](docs/evidence/20261025-calendar-cards/notice-cards-employee-390.png).

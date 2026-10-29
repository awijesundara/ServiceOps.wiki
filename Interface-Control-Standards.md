# Interface control standards

Shared action buttons, text fields, native/select-search controls, checkboxes and radios use common geometry, theme-aware borders and keyboard focus. Standard controls have a 38px minimum height, with shared density and touch-target tokens for compact and coarse-pointer layouts. Action buttons share 6px corners and 14px type. Textareas remain resizable. Existing switches, theme cards, icon tools and hierarchy expanders retain their component behavior.

Project and plan navigation uses a tinted active tab and a persistent 3px underline, in addition to `aria-current`. Work-item tabs retain `aria-selected` with equivalent treatment. Navigation remains scrollable on narrow screens and keeps the dark ServiceOps sidebar.

Implementation: `design_system/tokens.json`, `components.css` and `themes.css` are the maintained source. `tools/build_interface_system.py` generates `static/controls.css` and `static/themes.css`, loaded by the existing application shell; dark styles are then generated through `tools/build_dark_theme.py`. Reusable template components are defined in `templates/_ui.html`. The administrator reference is `/admin/interface-standards`. Run both builders with `--check` and `python -m tools.check_interface_system`; pytest enforces generated-output and override contracts. [Current design and acceptance](Interface-Design-System-2026-10-24). New module action buttons should use `.button` or `.primary`; avoid introducing independent dimensions. Disabled, read-only and focus states are shared. Theme palettes retain their colors.

Validation: project interaction/browser checks, ticket creation form focus, preferences switches/theme cards, and axe WCAG checks at desktop light/dark and phone widths. Full regression suite: 2143 passed, 202 optional checks skipped. Accepted on MicroK8s Helm **225**. The final focused run passed 22 checks with 2 optional skips. All 92 runtime source hashes matched, five deployments were ready, migration head remained `20261018_0133`, data/PVC identities were preserved, and the Helm health test and public Access checks passed. [Acceptance evidence](docs/evidence/controls-20261018/acceptance.json). Live authenticated browser sign-in was not exercised; browser acceptance used isolated test data.

## Current sizing and spacing — 2026-10-24

| Element | Standard |
|---|---|
| Text actions and single-line fields | 38px; compact 34px; coarse-pointer 44px |
| Action type and corners | 14px / 20px line height; 6px radius |
| Surface frames | 8px radius; shared neutral border |
| Panel padding | 20px desktop; 16px phone |
| Page gutter | 32px desktop; 24px tablet; 16px phone |
| Spacing scale | 4, 8, 12, 16, 20, 24, 32px |
| Action / field / column gaps | 8px / 12px / 24px |
| Navigation and compact tools | Component roles retained; touch-aware lookup targets |

Accepted on local MicroK8s **Helm 251**: 52 screen/layout combinations, 23 browser control/workflow scenarios and 85 functional checks passed. Live delivery checks passed. [Acceptance evidence](Interface-System-2026-10-24).

Plain Search/Save buttons use the same contract as classed actions. Labelled fields align their actions to the control bottom; phone rows may stack. Record/list frames align with the page gutter, without negative expansion. Grid cards do not accumulate stacked-section margins. Hidden similar-incident and hold-reason panels occupy no layout space. Multi-select input heights account for their containing border. Density changes must not leave unclassed actions at a fixed height. Use `:where()` for the single-line field defaults so integrated controls can define their inner geometry without ever-higher specificity.

## Workspace top navigation

Your work, Projects, Filters and Plans now retain a server-rendered selected-section marker across reloads and deep links. Parent sections use `aria-current="location"`; exact destinations use `aria-current="page"`. Selection uses a tinted surface and 3px underline, with a bright indicator in dark mode. Create remains an action with a visible indicator on its destination.

On screens below 1200px, the menu occupies a second, horizontally scrollable header row instead of disappearing. Focus remains visible and the page itself does not scroll horizontally. The dark ServiceOps sidebar is unchanged.

Validation: 20 focused tests passed, 2 optional checks skipped, including real navigation at 1440px light/dark, 1000px and 390px, keyboard focus, axe WCAG checks, ticket controls and preferences. Accepted on MicroK8s **Helm 226**, with all five deployments ready, 93 runtime source hashes verified, restore-tested backup, unchanged database/PVCs, retained Helm test and public Access checks passed. [Acceptance evidence](docs/evidence/topnav-20261018/acceptance.json). Authenticated browser checks used isolated test data.

## Project menu and neighboring controls

Project navigation contains only Your work, Projects, Filters, Plans and Create. The global Dashboards destination remains in the main ServiceOps sidebar, outside project navigation.

Single-line form controls share actual heights: 38px normally, 34px in compact mode, and 44px on touch devices (including compact touch layouts). Density-aware padding keeps neighboring actions and fields aligned. Search-icon spacing, filter-row baselines, timeline action buttons and date-range alignment are consistent. Narrow heading action rows wrap whole buttons with single-line labels, preserving equal touch targets. Textareas and multiple-choice lists retain appropriate height. Hidden actions and the mobile-only filter toggle retain their intended visibility.

Browser geometry checks compare rendered neighboring fields/actions on board, backlog and timeline pages in all three layouts, including the timeline heading actions. Screenshots are reviewed alongside keyboard, interaction and WCAG axe checks. Accepted on MicroK8s **Helm 227**. 2143 regression tests and 29 focused/browser checks passed (209/2 optional skips). Restore-tested backup, 93 runtime hashes, five ready deployments, unchanged migration head/data/PVCs, Helm health test, public Access and startup logs verified. [Acceptance evidence](docs/evidence/layout-20261018/acceptance.json). Browser journeys used isolated test data; live authenticated browser sign-in was not exercised.

### Reviewed layouts (isolated test data)

![Aligned backlog filters](assets/screenshots/layout-20261018-backlog-standard.png)

![Aligned timeline controls](assets/screenshots/layout-20261018-timeline-standard.png)

## Approval queue controls — 2026-10-24

The `/approval-chains` queue uses a scoped `.approval-workspace` layout. Approval summaries cannot stretch comment fields or action buttons vertically. Direct and delegated forms use the shared 38px/34px/44px control tokens, top alignment, and a single-column phone layout. Pending panels and the chain list share the same outer edges. Chain and record names wrap instead of disappearing behind ellipses. Table scrolling remains inside its container on small screens. Comment controls and pagination have explicit accessible names; history toggles identify the controlled history rows. These styles do not modify other application list layouts or approval authorization.

## Requester service overview — 2026-10-24

Keep service health compact and independent from potential CHG impact. Show only tenant-scoped published offerings; never label an empty or failed query as healthy. At most three current issues appear with text labels and color dots, ordered outage before degraded. Provide a tenant-specific View all link. The shared Home has three core actions and no separate popularity section. Preserve existing support records and keep controls usable on phones and in dark mode.

## Shared employee actions across roles — 2026-10-24

Home service shortcuts and status are employee features, independent of operational authorization. Include the same component for requester and staff homes; keep exactly one incident shortcut, Get help. Never require role demotion or promote accounts to Agent merely to reveal employee services. Staff queues and approvals remain role-governed.

## Compact status and planned work — 2026-10-24

Keep Home to three core actions and one status surface; access requests belong under Request something. Do not reintroduce a separate popularity section. Present active/current outages separately from freezes and potential planned change impact. Cycle planned notices in the shared one-at-a-time feed; keep detail/pagination on the signed-in Service status page. Show dates in user timezone, preserve ticket/CI visibility, and never expose internal freezes through the public status page.

## Service notice ticker — 2026-10-24

Home presents one notice at a time. Use an eight-second dwell and short upward transition, reserve stable content height, and provide previous/next and pause. Suspend on focus, hover and hidden documents. Start paused for OS/account reduced motion and avoid automatic live announcements. Never move keyboard focus with a slide. Keep the full status page as the fallback and omit rotation for a single item.

## Dashboard composition

Assigned work, SLA cards and recent activity must be children of `.ui-stack`; `.dashboard-columns` uses `--section-gap` too. Reset nested panel margins to avoid adding a second gap. A single card spans the row; inner tables own horizontal scrolling. Heading information icons use the shared 8px spacing token and an accessible explanation. Validate actual populated SLA states, not just an empty Home. [Populated-state correction](Dashboard-Section-Spacing-2026-10-24).

## Calendar and notice cards — 2026-10-25

Use the shared generated calendar for editable native date/datetime inputs. Known range names resolve within their form to one start/end dialog; unrelated dates stay single. Keep original inputs, validation and timezone parsing. Do not introduce page-specific picker libraries. The selected B layout supersedes notice cards: keep service status above a thin, single-line Updates strip. Headlines roll upward every four seconds, with pause/reduced-motion support and unchanged server visibility rules. Maintained behavior lives in `design_system/calendar.js` and `notice-cards.js`; the builder generates runtime assets and pytest checks currentness. [Current implementation](Calendar-and-Notice-Cards-2026-10-25).

## Slim rolling updates — selected preview B

Use the shared 36px strip minimum, no visible play/pause button, single-line ellipsis and four-second interval. Keep full headline text in its linked content/tooltip. A single notice has no rotation control. Hover, keyboard focus and reduced motion suspend automatic updates; Space toggles persistent pause on a focused headline and arrow keys provide manual browsing. [Current acceptance](Slim-Updates-Feed-2026-10-25).

Empty Updates must be omitted by the server, including the label, controls, border and reserved space. Keep the independent service-health summary visible. The deployed implementation already enforces this guard; employee/admin and browser regressions verify it.

The visible play/pause button has been removed at user request. The feed must initialize without a control container and must reserve no button space. [Acceptance](Updates-Without-Button-2026-10-25).

## Settings, permissions and table access — 2026-10-29

Use a single settings frame with equal internal gutters and inset dividers; keep fieldsets borderless inside the frame and omit the final divider. A setting group owns its save form, so an unfinished independent destination cannot block a preference save. Preserve the originating category after save. Preference tabs expose selected state, panel relationships and orientation-aware keyboard navigation; switches retain 44px touch targets. Provider disclosure forms must accommodate their complete contents without a maximum-height cap. Read dictionary permission flags explicitly to avoid collisions with methods such as `update`, and align permission headings with their cells. Make overflowing table panels keyboard focusable and show visible focus. [Review and evidence](UI-UX-Review-2026-10-29).

# ServiceOps implementation plan

## Dependency and CI verification — 2026-12-22

[PR #54](https://github.com/awijesundara/ServiceOps/pull/54) builds on the merged worker changes. The requirements match #52 across all three manifests. The seven runtime updates cover Authlib, urllib3, psycopg, pyotp, pysnmp, boto3 and httpx. Test tooling updates cover pytest-xdist, Ruff, Babel, PyYAML and Playwright. Both CodeQL calls use the same upstream 4.39.5 commit. Cosign installer advances to 4.1.4. The Cosign binary and release policy remain unchanged.

Docker QA passed pip consistency and Ruff, 2,497 default tests with 275 skips, 32 PostgreSQL cases, 18 release checks and 100 browser smoke cases with six skips. The notification tab passed at 390, 1440 and 2560 pixels. Counts are per run and overlap. See the pull request for hosted check results.

## Second stability review — 2026-12-22

[Signed candidate cf80887](https://github.com/awijesundara/ServiceOps/commit/cf808871d9fae0e2fbd6b7f8df796f3371fb9968) on `fix/worker-stability-20261222` includes the nine fixes from the second review. It is based on v1.114.17 and keeps the upstream RT import changes. The worker migration follows `20261124_0152` and advances the schema to `20261222_0153`. On the rebased tree, 68 focused tests passed. The isolated PostgreSQL 16 downgrade and roll-forward rehearsal preserved the checked fingerprints and row counts across 185 tables and 100,098 rows, including 100,000 synthetic records. The new delivery and mailbox fields were empty during rehearsal.

Earlier local tests before the rebase are summarized below.

The PostgreSQL workflow test forced overlapping processors and confirmed that the 60-minute wait remained in force. Tests covered mixed provider responses, disabled devices, legacy receipts, delivery exhaustion, malformed events, budget enforcement and telemetry failures. The tenant tests processed 50, 5 and 0 across three passes. A local IMAP protocol fixture with 51 messages left the first 50 unread and acknowledged only UID 51 on the second pass. A live Docker worker marked a malformed event Dead and completed the next valid one. Health and readiness returned HTTP 200 and no overdue events remained.

The default Docker suite passed 2,489 tests with 275 skips and 54 warnings. That run began before the event server shutdown change. The final focused run passed 69 tests with PostgreSQL enabled for workflow and real-time scenarios. The run treated unraisable exceptions as failures after correcting event stream shutdown. Chromium with axe verified the degraded worker view at 390 and 1440 pixels. The 21 changed source, migration and test files matched the local QA container. This evidence supersedes the initial schema and worker notes below. Live provider behavior, embedded IPFS and cluster acceptance remain unverified.

## Initial background worker changes — 2026-12-22

Local QA completed on the v1.114.14 checkout with PostgreSQL 16 at Alembic head `20261031_0151`. The new worker uses independent schedules, per-event leases and destination checkpoints. The SQL worker and the embedded scheduler share failure isolation. The embedded IPFS deployment was not exercised.

Docker QA passed 523 application, security, migration-policy and integration checks, nine real-time checks, four recovery tests and one desktop/mobile Chromium test with axe. The Helm replica check skipped in Docker passed separately with host Helm. In an isolated four-event trial, SIGTERM during a five-second webhook left three pending, one delivered and zero idle-in-transaction sessions. Restart produced four delivered rows and four distinct receipts. The concurrency test forced lease expiry and verified that a stale writer could not overwrite the new result. The initial attempt remained marked Unknown.

No rollout or release. The MicroK8s pause for CCTV capacity remains in effect by design. Follow the deployment procedure only when resumption is intended.

## Whole-product UI and usability review — 2026-10-29

Completed notification border/spacing, independent save forms, category restoration, keyboard tabs/switches, unclipped provider forms, accurate CI Update grants and aligned permission columns, missing form labels and keyboard table scrolling. Inventoried 261 GET route families; 250 page variants across four screen/theme modes plus account/role/MFA checks passed **1,080 page checks**. Clean full suite: **2,390 passed, 261 optional skips**. Accepted on local MicroK8s **Helm 275**, app **1.114.6**, candidate digest `sha256:794d3c0aff6cc8e9d57235053f1841495958d2cf1bcdf32c0b41fec824c68141`, with restore-tested backup, unchanged schema/data/PVCs, ready web/workers, matching runtime source, successful Helm test and protected public boundaries. No GitHub publication. [Design, screenshots and acceptance](UI-UX-Review-2026-10-29).

## Authentication and malformed-input review — 2026-10-28

Fixed a mobile Keycloak handoff lockout gap, malformed Referer failures after saves and non-object JSON failures in push subscription routes. Added route-level regressions; focused checks (58), PostgreSQL checks (10) and browser/accessibility checks (3) pass. Full suite: **2,349 passed, 246 skipped**. Accepted on MicroK8s **Helm 270** with verified backup/restore, health, schema, storage, Cloudflare boundaries and logs. [Review evidence](Code-Review-2026-10-28). Source and documentation remain unpublished.

## Governed release v1.114.0 — 2026-10-25

Published the accepted service ownership/interface changes and security corrections through the signed minor-release workflow. All hosted build, security, browser and five-platform RPM gates passed; image/RPM provenance, SBOM and checksums independently verified. Accepted on MicroK8s Helm 259 with 732 source hashes, unchanged schema/data/PVCs, healthy workers, retained Helm test and public Cloudflare protection. Explicitly approved retention cleanup and dismissal of the two documented CodeQL false positives are complete. Only v1.114.0 remains as a release/tag; GitHub reports zero open CodeQL, Dependabot and secret-scanning alerts. Unpatched OS-image advisories remain documented. [Release and evidence](Release-v1.114.0-2026-10-25).

## Security, performance and maintenance review — 2026-10-25

Corrected provider quota truncation, daylight-saving reset waits, malformed CSRF/metrics token handling and repeated service-CI queries. Updated the vulnerable setuptools pin and repaired portable deployment-policy test setup. Preserve existing UI work and version 1.113.67. Python requirements audit is clear; unpatched OS-image advisories remain explicitly tracked. Completed: 2,290 application tests passed (242 opt-in skips), 10 real PostgreSQL checks and 31 final focused checks passed. Accepted on MicroK8s Helm 258 with verified runtime source, backup/restore, schema/storage, workers, health and Cloudflare boundaries. [Review and evidence](Code-Review-2026-10-25).

## Updates without a play/pause button — 2026-10-25

Removed the visible play/pause control and its reserved spacing from the slim Updates line. Rotation works independently of controls, retains its four-second interval, hover/focus suspension and reduced-motion behavior, and supports Space to pause/resume on a focused headline. Empty updates remain hidden. Accepted on local MicroK8s Helm **257**, with five browser scenarios, 19 functional regressions and live rollout/storage/health checks passed. [Acceptance](Updates-Without-Button-2026-10-25).


## Slim rolling updates — selected preview B — 2026-10-25

Replaced notice cards with the user-selected compact two-line layout: existing service status and View all above a single rolling Updates line. Four-second rotation, pause, reduced-motion defaults, keyboard browsing and original visibility rules are preserved. Accepted on local MicroK8s Helm **256**, with five Home scenarios, 56 cross-module page/layout checks, 18 functional regressions and live delivery checks passed. [Design and acceptance](Slim-Updates-Feed-2026-10-25).


## Shared calendar and rotating notice cards — 2026-10-25

Implemented one-calendar date-window selection across known range forms and the user-selected responsive notice cards. Source lives in `design_system/` with generated-output checks. Native values, timezone parsing, constraints and authorized notice queries remain intact. Accepted on local MicroK8s Helm **255**, with calendar, notice-card, cross-module, functional and live-delivery checks passed. [Design and acceptance](Calendar-and-Notice-Cards-2026-10-25).


## Populated dashboard section spacing — 2026-10-24

Corrected the missing shared vertical layout between Assigned to me, SLA cards and Recently updated. These sections now compose the reusable stack, use the same 20px section-gap token vertically and horizontally, and reset child margins. A single SLA card spans the row. Heading information icons use an 8px shared gap and accessible explanations; tables scroll within their panel rather than overflowing the page. The previous cross-module checks used empty SLA data and did not establish consistent populated dashboard spacing. A new browser regression seeds real SLA records and tests both, one and no SLA cards. The override guard now rejects new fixed section gaps as well as shared button dimensions. Accepted on local MicroK8s Helm **253**, with 16 populated/conditional dashboard states, 56 cross-module page/layout checks, functional and live delivery checks passed. [Correction and acceptance](Dashboard-Section-Spacing-2026-10-24).


## Central interface standard — 2026-10-24

Shared interface tokens, responsive modes, component styles and theme palettes now live in the application `design_system/` directory. A deterministic builder generates the runtime stylesheet; pytest rejects stale output and new fixed button geometry in page styles. Conflicting legacy button dimensions have been removed. Reusable Jinja buttons, fields, panels and action cards serve the component reference and employee Home. Administration → Platform & security → Interface standards provides accessible sample components and is also available through menu search. Accepted on local MicroK8s Helm **252**, with 56 page/layout checks, 11 control scenarios, 30 functional checks and live rollout/health/storage checks passed. [Design and acceptance](Interface-Design-System-2026-10-24).


## Shared interface system and cross-module geometry — 2026-10-24

Consolidated shared action geometry (38px standard, 34px compact, 44px touch), including unclassed Search/Save actions and column tools. Added shared spacing/surface/gutter tokens; aligned record/list frames to content edges, normalized panel and form spacing, aligned labelled-field actions, corrected integrated multi-CI control sizing, normalized preference navigation and prevented wrapped table action labels. Removed hidden-panel footprint that reserved a large empty incident-form gap. Navigation/cards/icon tools retain their component roles. 52 page/layout combinations pass exact geometry, no-overflow and axe checks. Eleven existing control/filter and twelve save-flow/ticker scenarios plus 85 functional checks passed. Accepted on local MicroK8s Helm **251**, digest `sha256:fe38cb358dba0975aaf11cf690e3bcd5226d5276c09a91b5b6190bec8c4bb2a2`; all rollout, live health/readiness, retained Helm test, Cloudflare, runtime/served stylesheet hashes and preserved roles/storage checks passed. [Acceptance evidence](Interface-System-2026-10-24).


## One-at-a-time service notice ticker — 2026-10-24

Replaced the Home notice list/disclosure with a compact one-at-a-time service feed. Outages/degraded services appear first, followed by the existing active/upcoming freeze and approved planned-work notices. Rotation advances every eight seconds with a short upward transition. Previous/next and explicit pause controls are available; hover, keyboard focus, hidden documents and page navigation suspend timers. Reduced-motion OS/account preferences start paused and suppress animation. A CSS grid reserves the maximum slide height, so cycling does not shift the rest of Home. Automatic changes are not live-announced; manual changes have a polite screen-reader announcement. With one notice, controls/rotation are omitted; without JavaScript, the first notice and View all remain usable. Data access, service health and internal/public separation are unchanged. Accepted on local MicroK8s Helm **250**, digest `sha256:e335d66c657979dd31a2c97c405e07821b42dddc4b65ba1ed68c4b81ecfcae45`. 82 regressions and four real-browser desktop/mobile ticker/accessibility scenarios passed. Live Home/detail rendering, health/readiness, four rollouts, retained Helm test, Cloudflare protection, runtime hashes and unchanged roles/storage passed. [Acceptance evidence](Service-Status-Feed-2026-10-24).


## Compact Home and internal service notices — 2026-10-24

Removed the duplicate Get access action and Popular Services section/query. Shared Home now has Get help, Request something (equipment/software/access), Find an answer, and the compact status area. Conditional HR action is preserved. Current service outages include the recorded outage start. Active/upcoming tenant change freezes and approved/in-progress readable changes affecting published services appear in a collapsed next-14-days notice section, previewing at most two items. Freeze windows are not outages; planned changes explicitly say potential impact, not confirmed downtime. View all opens the new authenticated `/service-status` page, with all published service health and 20 notices per page. Public `/status/<slug>` keeps its published-health/incident scope and exposes no internal freeze titles. Notice queries enforce ticket visibility, CI readability, tenant scope, publication, live time windows and valid date ranges. Accepted on local MicroK8s Helm **249**, digest `sha256:995c8d2662cb570cecebacfe3efb624d1b31071a59d7a8f57127cb2b8e334eea`. 81 regressions and four desktop/mobile browser/accessibility scenarios passed. Live Home/detail rendering, health/readiness, four rollouts, retained Helm test, Cloudflare protection, runtime hashes, storage and unchanged role/group assignments passed. [Acceptance evidence](Compact-Service-Status-2026-10-24).


## Shared employee homepage and one incident action — 2026-10-24

Merged duplicate Get help / Report an issue into one **Get help** action and removed the staff homepage's duplicate Report an incident button. A shared employee-service template and context now provide Get help, Request something, Get access, Find an answer, compact published service status and popular catalog services to Requester, Agent, Manager, Admin and Superadmin Home without role switching. Staff operational queues, assigned work, approvals and SLA widgets remain. Conditional HR access remains available. Existing roles and group assignments are preserved: Requester is a permission level for internal employees who raise requests, not an external-client profile. No role migration or permission elevation is necessary. Accepted on local MicroK8s Helm **248**; retained health test and all rollout checks passed. 77 regressions and four desktop/mobile browser/accessibility scenarios passed; live rendering passed for Requester, Agent, Manager and Admin, and assignment hashes are unchanged. [Acceptance evidence](Shared-Employee-Home-2026-10-24).


## Requester homepage service overview — 2026-10-24

The existing self-service Home now includes Get help, Request something, Get access, Report an issue and Find an answer shortcuts with accessible decorative icons. Get access filters the active tenant catalog to Access; popular services show up to four active offerings ordered by actual non-cancelled/non-rejected request counts, then name/ID, with direct catalog anchors. No ordering action is triggered by navigation. The compact status strip uses shared public service-health logic: tenant-scoped published services only, open outage before degraded status, up to three affected services, healthy collapsed to one line, and explicit unpublished/unavailable states. View all links directly to the current organization's status page. Existing incidents, requests, caller-waiting and HR sections remain available. No migration is needed. Accepted on local MicroK8s Helm **247**, immutable digest `sha256:f68f4a2de04af397bfd1b6e5b1198f5e5bffd3ba0f9345309a65b40687d92caa`: 31 focused regressions, 41 localization checks and two desktop/phone browser/accessibility scenarios passed. All four deployments, live health/readiness, retained Helm test, runtime hashes, Cloudflare protection and unchanged PVC checks passed. [Acceptance evidence](Requester-Home-2026-10-24).


## Approval queue interface repair — 2026-10-24

Reproduced the screenshot's misaligned list (18px outside the pending panel), stretched decision controls and truncated chain titles. The approval queue now owns a scoped responsive layout: 40px comment/action controls aligned at the start of their summary, aligned full-width panels, readable wrapped chain/target names, and stacked phone actions. Direct and delegated decision forms retain existing behavior. Comments have accessible labels, pagination names/disabled semantics are explicit, and history toggles identify their controlled rows. Accepted on local MicroK8s Helm revision **246**: 75 functional regressions and four desktop/tablet/phone browser/accessibility scenarios passed. All four deployments are ready; health/readiness and retained Helm test passed, public Access returns 302, and persistent storage identities are unchanged. [Acceptance evidence](Approval-Interface-2026-10-24).


## Team-owned services — 2026-10-23

Services use one required **Owning team**, with no person selector or automatic assignment to the administrator creating the service. Eligible active teams are tenant-scoped; approval-only groups cannot be chosen. Existing person references are retained as historical data and are not reassigned when editing a service. Existing services without a team remain intact until an administrator assigns one in the editor. Migration `20261023_0143` makes the legacy person column nullable without deleting it or backfilling a fictitious person. PostgreSQL and SQLite migration round trips and downgrade guards passed. Accepted on MicroK8s **Helm 245**, application **1.113.67**, schema **20261023_0143**, private-registry digest `sha256:842a05983ebf1d076207f674f7e9a7df3c097dbbe6b3b2425cd90d3f252c212d`. 91 focused regression checks, 4 PostgreSQL/SQLite migration checks and 2 real-browser/accessibility scenarios passed. Backup `serviceops-20261023T141441Z.dump` was restore-tested (183 tables, 489 tickets, previous schema head). All four rollouts and retained Helm health test passed; health/readiness returned 200, public Access returned 302, storage identities were unchanged and recent logs had no error markers. Live rendering verified the team-only form and nullable legacy person column. The before/after assignment digest matched for both existing services. Six deployed runtime hashes matched local source. Source/wiki changes remain local and unpublished. [Acceptance evidence](Service-Team-Ownership-2026-10-23).


## Service editor and visible CHG impact counts — 2026-10-23

Redesigned Service offerings as a searchable list with compact owner/team/CI-count summaries and an expandable editor per service. A service and its selected CIs can be created in one transaction. Existing details can be edited without replacing assignments; CI roles can be changed individually and CI links removed explicitly. Saves restore the same open service editor with accessible confirmation. Creation and add-CI pickers use separate explicit labels so clicking a selected result cannot accidentally activate a chip's Remove button. Mobile CI rows become labeled cards. Public status-page publishing is a separate secondary section.

The CHG **Impacted Services/CIs** tab and section header now show separate service and manually linked CI counts, avoiding a mixed total. Accepted on MicroK8s **Helm 244**, application **1.113.67**, unchanged schema **20261023_0142**, private-registry digest `sha256:e9b9fe1282d3778fd13cdf6f52f18c1125db72770914b36b54b94ed2f3823c3d`. 86 focused regression checks passed; the final 19 save checks include a new maximum-length-name audit regression. Both final desktop/mobile browser and accessibility scenarios passed, as did catalog, generated dark-theme, Ruff, compilation and whitespace checks. Backup `serviceops-20261023T135956Z.dump` was restore-tested (183 tables, 489 tickets). All four deployments rolled out; health/readiness returned 200, public Access returned 302, PVC identities were unchanged, and eight deployed runtime hashes matched the tested source. Read-only live checks rendered the new service editor and verified **CHG0011031** displays one service and zero manual CIs. Source and wiki changes remain local and unpublished. [Design and acceptance](Service-Editor-2026-10-23).


## CHG services derived from affected CIs — 2026-10-23

The **Impacted services/CIs** tab now derives business service offerings from the change's primary CI and additional affected CIs. Each service appears once, with the readable mapped CIs that explain its impact, criticality and status. Manual impacted-CI links remain separate. Current mappings are read on access, so scope additions/removals and mapping removals take effect without creating stale TaskCI rows. The web UI and REST `TicketDetails.impacted_services` use the same tenant- and CI-class-filtered calculation; requester responses contain an empty list. No additional schema migration is required. Accepted on MicroK8s **Helm 242**, version **1.113.67**, unchanged schema **20261023_0142**, private-registry digest `sha256:4fd8c59bc13b5d0476bc3465a091550ec8ca006e031970cb00b7c26a05eb734b`. **83 focused regression checks and 2 real-browser/accessibility checks passed**. Backup `serviceops-20261023T131806Z.dump` was restore-tested (183 tables, 488 tickets). Web, worker, AI-worker and event rollouts succeeded; health/readiness returned 200, retained Helm test passed, public Access returned 302, PVC identities were unchanged, and recent logs had no error markers. Five deployed runtime hashes matched local source. Read-only verification of existing **CHG0011030** found and rendered its mapped service. Changes remain local and unpublished. [Acceptance evidence](Change-Service-Impact-2026-10-23).


## Create service offerings in the web UI — 2026-10-23

Local implementation adds **Create service offering** to Administration → Service configuration → Service offerings (`/service-operations/settings/service-offerings`). Administrators enter a name, choose an active owner, optionally choose a support team, and set criticality. Saving returns to the same page with confirmation and the existing CI linking controls. Owner and team references are tenant-scoped; invalid inputs and duplicate names are rejected and successful creation is audited.

Migration **20261023_0142**, after **20261021_0141**, replaces global service-name uniqueness with `(tenant_id, name)`. Downgrade refuses shared names before changing the schema. Accepted on MicroK8s **Helm 241**, application **1.113.67**, schema **20261023_0142**, immutable private-registry digest `sha256:8c99575f7f74ff2e88e67122a433770f17f3eb3e95906903208a80fd5b437c6b`. This remains an unpublished local candidate. Backup `serviceops-20261023T124517Z.dump` was restore-tested before upgrade. All four application deployments rolled out; health/readiness returned 200, retained Helm test passed, public Cloudflare Access returned 302, recent new-pod logs had no error markers, and PVC identities and 487 tickets were preserved. Full regression run: 2241 passed, 218 skipped, four initial failures. After catalog regeneration, all 41 localization checks passed; three filesystem-copy failures passed on identical sources copied without SMB flags. Final creation/linking checks: 19 passed; PostgreSQL/SQLite migration round trips: 2 passed; real desktop light/mobile dark browser and accessibility checks: 2 passed. No GitHub publication was requested. [Acceptance evidence](Service-Offering-Creation-2026-10-23).


## Security and dependency completion — 2026-10-19

Completed seven dependency PRs; no open GitHub security alerts. Signed fixes released as v1.113.56 and accepted on MicroK8s Helm 231. Local QA: 2161 application and 31 PostgreSQL checks passed; 47 browser checks on the dependency batch plus 37 focused checks on the final source passed. Approved obsolete-branch cleanup is complete: eight branches deleted, full protections restored, unmerged work preserved. [Review and status](Security-and-Dependency-Review-2026-10-19).

## Review, QA and governed publication — 2026-10-18

Upstream v1.113.51 reconciled with the local UI changes. Fixed migration-unsafe rollback paths, hostile numeric validation and off-screen selected tabs; expanded hosted regression coverage. Shipped in v1.113.52 and included in the accepted v1.113.56 release. [Review and evidence](Release-QA-2026-10-18).

## Focused project menu and balanced controls — 2026-10-18

Removed the unrelated Dashboards link from project navigation; unified actual control heights/padding by density and aligned toolbars/timeline actions. Corrected desktop filter-toggle and hidden-action visibility. Accepted on MicroK8s **Helm 227**, unchanged version **1.113.50** and schema **20261018_0133**. **2143 regression tests and 29 focused/browser checks passed**, with 209/2 optional skips respectively. Backup/restore, 93 runtime hashes, all five deployments, readiness, retained Helm test, public Access, logs and unchanged production data/PVCs verified. Changes remain local; no GitHub publication requested. [Control standards](Interface-Control-Standards).

## Workspace top-menu selection — 2026-10-18

Implemented route-aware active-section backgrounds/underlines and responsive scrollable navigation. 20 focused checks passed (2 optional skips). Accepted on MicroK8s **Helm 226**, unchanged version/schema. Backup/restore, 93 runtime hashes, all five deployments, readiness, retained Helm test, public Access, logs and unchanged data/PVCs verified. Changes remain local; no GitHub publication requested. [Navigation standards](Interface-Control-Standards).

## Consistent controls and clear project tabs — 2026-10-18

Implemented shared action/form controls and a clearly highlighted current project tab. Accepted on MicroK8s **Helm 225**, unchanged version **1.113.50** and schema **20261018_0133**. **2143 regression tests and 22 focused/browser checks passed** (202 and 2 optional checks skipped respectively). Backup/restore, 92 runtime source hashes, web/workers/controller, readiness, retained Helm test, public Access and unchanged data/PVCs verified. No GitHub publication requested. [Control standards](Interface-Control-Standards).

## Screenshot-aligned Premium workspace — accepted, 2026-10-18

Accepted on MicroK8s **Helm 224**, schema **20261018_0133**, unchanged version **1.113.50**. The dark ServiceOps sidebar is retained. Summary, dense editable timelines, combined custom/work hierarchy, saved plans/views/scenarios, team capacity/program allocation, audited visual automation, Forms/Pages/Reports/Shortcuts and installation controls are implemented. Program dates are dependency-safe within their iteration and require review/apply.

**2143 tests passed, 199 optional checks skipped; 29 browser checks, 22 PostgreSQL checks and 60 final focused checks passed.** Backup/restore, 91 deployed runtime hashes, web/workers/controller, readiness, retained Helm test, public Access and unchanged production data/PVCs verified. The owner explicitly approved cluster-wide RBAC; both API servers now enforce Node/RBAC and all 32 configured workloads were verified. Real synthetic sandbox creation, network/RBAC isolation, PostgreSQL program allocation/review/apply, deletion and clean storage reuse passed; temporary environments and maintenance resources were removed.

[Usage](Project-Planning) · [Screenshots, design and acceptance](Premium-Workspace-2026-10-18) · [RBAC verification](MicroK8s-RBAC-Approval-2026-10-18). Broader Jira/JSM gaps remain explicit in the [capability assessment](Jira-Premium-Assessment); this is not a blanket parity claim. Changes remain local; no GitHub publication was requested.


## Planning and consistent project navigation — 2026-10-18

Accepted on MicroK8s **Helm 220**, additive schema **20261017_0131**, unchanged application version **1.113.50**. The screenshot scope is implemented: rich/grouped backlog controls, inline editing and personal preferences, hierarchy/dependency timelines, persistent scheduling drafts with selective review/apply, calendar, linked goals and team workload. Navigation uses the shared ServiceOps sidebar. **2122 functional tests passed, 190 skipped; 22 browser, 20 PostgreSQL and 16 realistic page checks passed**. Backup/restore, 58 deployed source hashes, web/workers, readiness, Helm test, storage/data, public Access and recent logs verified. [Usage](Project-Planning) · [Evidence](Project-Planning-2026-10-18). This advances B-451/B-453/B-459; broader Jira/JSM Premium capabilities remain tracked separately.


## Jira-inspired project workspace — 2026-10-17

Accepted on MicroK8s **Helm 219**: contextual project navigation, compact board controls/cards, sprint navigation beside the backlog and focused work-item layout. Admin/member/viewer permissions and existing workflows preserved. 112 focused tests, 18 browser cases and 30 realistic page/layout checks passed; two optional tests skipped. Backup/restore, 45 source hashes, workers, readiness, storage, Access and logs verified. [Design and evidence](Project-Workspace-Design). Version/schema unchanged; the complete Premium phases remain open.

## Project UI review fixes — 2026-10-17

Accepted on MicroK8s **Helm 218**: visible accessible board flags, accurate sprint-query help and separate responsive sprint actions. Schema and application version unchanged. 87 functional tests and 12 browser cases passed; two optional functional cases skipped. Backup/restore, source hashes, workers, readiness, Helm health test, storage, public Access and logs verified. [Evidence](Project-UI-Fixes-2026-10-17). These close the three sample-review findings; the remaining Premium programme is still open.

## Sprint/backlog lifecycle and core reports — 2026-10-17 (B-450/B-451/B-452)

Accepted on MicroK8s **Helm 217**, additive schema **20261017_0130**: parallel sprints, backlog assignment/ranking, start/closure/carry-over, frozen scope/velocity, daily charts and history, scoped REST and sprint JQL. The private-project stale-command race and dark select arrow rendering are fixed. [Delivery evidence](Project-Sprints-2026-10-17) · [Guide](Project-Sprints). Full default suite 2,095 passed; PostgreSQL 16; browser 14 with final sprint journeys rerun. The complete phases and B-453–B-459/B-470/B-471 remain open; no claim of full Jira/JSM parity or GitHub publication.

## Search history and reporting — 2026-10-17 (B-450)

Accepted on local MicroK8s Helm **214**, schema unchanged at `20261017_0129`: same-event CHANGED predicates, complete UTC reporting boundaries and increments, personal watch/vote/view collections and release-version functions. Existing offset date comparisons are corrected. [Evidence](Project-Search-Functions-2026-10-17). B-450 and B-451–B-459/B-470/B-471 remain open; this does not complete Jira/JSM Premium parity. No GitHub publication.

## Project search foundation — 2026-10-17 (B-450)

Core query parsing, the cross-project navigator, owned/shared saved filters, personal favourites, CSV export and matching REST interfaces are accepted on local MicroK8s Helm 213 (schema `20261017_0129`); no GitHub release was made. [Delivery evidence](Project-Search-Delivery-2026-10-17). Migration `20261017_0129` is additive. This is the first B-450 slice; the continuation above adds CHANGED and reporting functions. WAS predicates, autocomplete, role-specific sharing and subscriptions remain open. [User/API contract](Project-Search).


## Previous acceptance: nested work and Premium comparison — 2026-10-17

B-468/B-469 implement recursive project subtasks and a cross-project planning baseline. Accepted on MicroK8s Helm 212 using a restore-tested backup, unchanged schema and an immutable local-registry digest. This is a local candidate, not a GitHub release; full Jira Premium parity remains open. See [capability assessment and delivery order](Jira-Premium-Assessment) and [delivery evidence](Nested-Project-Work-2026-10-17). The existing B-450–B-459 foundations remain necessary; operational Premium controls are B-470 and JSM Premium assessment and implementation are B-471. The owner explicitly confirmed both products on 2026-10-17, superseding the previous project-only scope.


## Previous acceptance: architecture and adversarial correctness — 2026-10-17 (B-467)

Verified local candidate **`cand-architecture-20261017`**, based on **v1.113.50** (`8dacbcd`), MicroK8s Helm **210**, image `localhost:32000/serviceops-server@sha256:20a0f15fe390e9fb5640c92020d83829df53641125d35cff98c92699e179c8ec`. Schema remains `20261016_0128`; all 487 tickets, 1,068 users and database/uploads PVC identities are preserved. This review is implemented and deployed for local acceptance, with no commit, push, version edit or hosted pipeline execution.

Validation: **1,994 passed, 161 skipped** in the full functional suite; **89 focused checks** (86 new regression cases, including eight real PostgreSQL cases, plus three query-budget checks); **9 Chromium/browser/accessibility** and **9 PostgreSQL real-time** checks; **155 final AI routing/privacy** checks after the diagnostic follow-up. Seeded malformed-input sweep: zero failing routes. Dependency audit: zero known vulnerabilities. Source/configuration/version/localization/Helm gates pass. Hosted execution of the new mandatory PostgreSQL CI step remains unverified until an authorized push.

Thirteen finding groups are fixed: single-use authentication, transaction/savepoint safety, approval concurrency, role/tenant consistency, permission-cache invalidation, numbering/time counters, hierarchy/resolution integrity, typed input and diagnostics. The proposed next architectural slices are a shared command-invariant matrix, gradual command-service extraction and wider PostgreSQL fault/interleaving tests. These are structural follow-ups, not deferred fixes for the reproduced defects. [Detailed findings and evidence](Architecture-Review-2026-10-17).

## Dashboard filter editor — 2026-10-16 (B-466)

**v1.113.50 released and deployed** (2026-10-17), signed source `1287a72`, governed release `8dacbcd`, GHCR image `ghcr.io/awijesundara/serviceops-server@sha256:eaf2eaacdbc4219f9dd11c3359e658f68342bfa977a7608f3159ad5823349760`, Helm **208**, unchanged schema `20261016_0128`. Browser regressions, hosted application/browser/security gates, all five RPM build/install/checksum/provenance checks, and live health/readiness/Helm/source/storage/public-access/log checks passed. All 487 tickets and 1,068 users remain present. Backup `serviceops-filter-release-backup-20261017` was restore-tested. [Delivery evidence](Filter-Editor-2026-10-17).

Dashboard drill-down preserves applied filters and their breadcrumb while the shared editor starts closed. Filter opens it; Escape and outside clicks close it with the correct `aria-expanded` state. Run and Clear return to a closed editor. Two Chromium journeys at 1440 px and 390 px and 11 dashboard tests pass. No schema or authorization changes. Browser behavior was tested with a disposable local application; live acceptance verifies the deployed script hash and runtime health.

## Review fixes — 2026-10-16 (B-465)

**Released and deployed: v1.113.49**, signed source `abce4b5`, governed release `01db050`, MicroK8s Helm **205**, immutable GHCR digest `sha256:ae3db567c8653ea0963cfbcab1b381188f19adb2c68c53451fee051a509255ad`. All five review defects are fixed: API comment visibility, rollback-aware request permission caches, last-project-administrator protection, explicit remaining estimates, and access-checked moved keys. The owner's earlier performance work is preserved and reconciled with the newer notification ETag behavior.

Validation: **1,916 passed, 151 skipped**, five desktop/mobile Chromium/accessibility checks, 25 regressions rerun from the mounted checkout. Hosted source, CodeQL, versioned application/browser/security, image signature/SBOM/provenance, and all five RPM build/install/checksum/provenance checks passed. Live health/readiness, retained Helm test, deployed source hashes, public API, Cloudflare Access and logs passed. Schema remains `20261016_0128`; database/uploads PVC identities are preserved. The pre-release backup restored 160 tables and 487 tickets. Source, wiki and deployment pins are published as authorized; unrelated capacity/Cloudflare edits remain local. See [delivery evidence](Review-Fixes-2026-10-16).

## Current acceptance — 2026-10-14 (Asia/Tokyo)

Current runtime: **local acceptance candidate `cand-review-final-20261014`**, image `localhost:32000/serviceops@sha256:474213e01d88fb37f7c2b18093f2ec6238a4832c11fea004f627401423a2cb76`, MicroK8s Helm revision **195**, migration `20261014_0127`. Based on source version `1.113.41`; this candidate is not a new governed release. Web, worker and events rollouts, health/readiness, retained Helm test and public Cloudflare Access are verified. Database counts remain 1,068 users and 487 tickets. [Review evidence](Review-Remediation).

B-462 is complete in the `pm-20261014` working tree and deployed for local acceptance. No commit, push, tag, version edit or release was made. The older status sections below are historical snapshots.

## Status and next steps — 2026-10-15

**Released and running:** **v1.113.46** (release commit `d66ae3e`, image `ghcr.io/awijesundara/serviceops-server@sha256:943801fa…10fd`, SLSA provenance verified), Helm revision **198**, migration `20261014_0127`. It combines v1.113.42–45 with configurable approval policies (B-460), requester withdrawal (B-461), the whole-application review fixes (B-462) and the B-463 interface and permission changes. Deploy later releases from this line; v1.113.45 and earlier cannot run against migration `0127`.

## Status and next steps — 2026-10-13

**Released:** **v1.113.40** (release commit `7411091`, image `ghcr.io/awijesundara/serviceops-server@sha256:eaceee78…ea0b`, SLSA provenance verified). It contains B-438 to B-441 and migration `20261013_0122`.

**Running now:** candidate `60fc1cb` (the same features before final QA fixes), Helm revision **188**, migration `20261013_0122`, events service and nginx edge enabled. A restore-tested backup for the release upgrade was taken (`serviceops-20261013T143803Z.dump`: 1,038 users, 322 tickets, 132 tables). The release upgrade waits for the owner's go-ahead.

**Done (2026-10-12 to 2026-10-13)**

| Item | Where |
|---|---|
| CI owning-team field only on main pickers; stale rack bar hidden (B-433) | 1.113.34 |
| Whole-application review: MFA lockout and single-use codes, equal-time unknown usernames, `no-store`, complete OpenAPI, worker `PUBLIC_BASE_URL` (B-434) | 1.113.35 |
| Malformed input answers 400, never 500; improvement owner tenant check; stability sweep tool (B-435) | 1.113.36 |
| 500-user evaluation; dashboard counts in SQL; compiled database driver (B-436) | 1.113.37, 1.113.38 |
| Review fixes: atomic TOTP replay guard, reset on re-enrolment, length check on changed values only (B-437) | 1.113.39 |
| Compact "View location" link; assignee profile avatar; plain name links; aligned profile panels; My tasks shows only my teams (B-438) | 1.113.40 |
| Live communication: ETag'd checks, one checking tab per browser, server-sent events via PostgreSQL `LISTEN/NOTIFY`, worker wake-up, browser Web Push (B-439) | 1.113.40 |
| Task board drop into empty lanes; approval chains link records, larger history toggle (B-440) | 1.113.40 |
| Optional RT reference on changes with automatic fetch (B-441) | 1.113.40 |
| Search indexes and faster ticket search, per-tenant asset tags, SCIM paging, live work lists, dead MFA helper removed (B-442) | Committed, next release |

**Deep QA before v1.113.40 (2026-10-13)**

| Check | Result |
|---|---|
| Full unit and integration suite (4 chunks) | 1,789 passed, 0 failed |
| Browser smoke: desktop, mobile, wide, keyboard, focus, reduced motion, 320 px reflow, axe | 100 passed (found and fixed: pages requested `/events/stream` where it is not routed, a console 404) |
| Opt-in browser tests: AI (PostgreSQL), rack location, admin assignment | 29 passed; two AI tests described the earlier interface and were updated |
| Feature browser QA (board, approvals, RT fetch, no script errors) | 15/15 |
| PostgreSQL live signals, events service end to end, worker wake | Passed |
| Stability fuzz, every page/form/POST/API, four roles, SQLite and PostgreSQL | 0 failing routes |
| Cross-tenant sweep of every id-based route | 3,710 requests, no leaks |
| Lint (ruff), CodeQL, supply-chain gate | Passed |

**Waiting on the owner**

1. Approve the production upgrade to v1.113.40 (backup ready; values prepared).
2. Scale production for 500 users: 4 web pods (1 CPU each) and PostgreSQL at 2 CPU. Needs both nodes and departs from the one-replica rule. [Performance](Performance-Load-Test)
3. Commit and release the request-scoped permission caches (reviewed, all tests pass, 3–9 fewer queries per page). They are uncommitted in the local checkout. Consider a smaller Gunicorn `max-requests` than 10,000.
4. Grant the deployment token write access to `awijesundara/k8s` so deployment history can be pushed.
5. Delete superseded GitHub releases and tags (v1.113.30 to v1.113.38) and completed one-off Jobs in `operations`.
6. Plan `API_TOKEN_PEPPER` (re-issues every API and mobile token), set `METRICS_TOKEN`, and document key rotation.
7. Enable Web Push (`WEB_PUSH_ENABLED`) and the RT change link (`RT_CHANGE_LINK_ENABLED`) when wanted; both are off by default.

**Project management (started 2026-10-14)**

A twelve-phase programme brings every Jira Software project management capability into ServiceOps (scope narrowed to Jira by the owner on 2026-10-14), connected to incidents, problems and changes: [Project management plan](Project-Management-Plan), with a complete Jira inventory (B-443, B-449 to B-459). Phases 1 and 2 (projects and work items; Jira work item completeness) are implemented and tested on a branch; phase 3 (JQL and filters) is next.

**Next engineering work**

The previous list is done (B-442, committed locally for the next release after v1.113.40 is deployed). Remaining candidates:

| Work | Why |
|---|---|
| Live updates for approvals and notifications pages | They still rely on the bell and timed checks |
| Translations for strings added since 2026-10-11 | Other languages show English for the new live-update, Web Push and RT texts |

## 500-user performance evaluation — 2026-10-12

B-436 sized ServiceOps for 500 all-day users on an isolated copy, fixed the two largest CPU costs (dashboard counting, pure-Python database driver) and deployed **v1.113.38** at Helm revision **185**. Production still runs one web pod; moving to four pods and a 2-CPU database is a pending decision. [Performance](Performance-Load-Test).

## Input stability — 2026-10-12

B-435 makes malformed input answer 4xx instead of 500 across forms, POST routes and the API, on SQLite and PostgreSQL, with a reusable sweep (`tools/stability_fuzz.py`). **v1.113.36** is deployed at Helm revision **184**.

## Whole-application review — 2026-10-12

B-434 re-reviewed the application and cross-checked every wiki page against the source and the running deployment. Second-factor sign-in now locks accounts on repeated wrong codes and refuses replayed codes; unknown usernames take as long as real ones; signed-in responses are not stored; the OpenAPI document lists every `/api/v1` route and a test keeps it complete. **v1.113.35** is deployed at Helm revision **183**, migration `20261012_0121`, after a restore-tested backup and provenance verification. Remaining operational items are listed in the backlog entry.

## CI owning team and rack location fixes — 2026-10-12

B-433 limits the **CI owning team** field to the main CI pickers, hides a stale rack location bar while a different CI is picked, and labels the Affected CIs relationship select. **v1.113.34**, Helm revision **182**.

## Review remediation — 2026-10-11

B-430 implements the four review corrections. API/chart regressions, 59 isolated browser checks, real PostgreSQL pagination checks and the final image scan pass; a fresh backup restored 131 tables and 322 tickets at head `20261011_0119`. Private process/schema probes and asynchronous audit/session DNS remove request-queue and DNS availability bottlenecks. The final 1,000-user run failed the performance gate (63.07% page failures; p95 60.01 s), while replicas stayed ready without restarting. The repeated suite passed 1,728 tests with one timing-sensitive failure; its entire text-security file passed 18 tests when repeated in isolation. Further throughput work remains. Production remains at Helm revision 180: automatic approval review rejected selecting a temporary local-registry image, citing the governed release requirement. No source publication or governed release is claimed. [Scope and evidence](Review-Remediation).

## Live theme preview and professional interface review — 2026-10-11

B-428 adds document-only live previews, reset and explicit saved/preview feedback; the existing account form remains the save boundary. Five additional palettes expand the picker to eleven choices. The review also covers shared surfaces, keyboard focus, non-color selection indicators, responsive preferences and embedded rack themes. No schema change. Ten desktop/mobile theme and workspace checks passed, including maximum account font scale; 43 localization/existing-theme checks passed. Lint, generated dark stylesheet and version consistency checks passed. The full suite passed: 1,705 tests, 141 environment/opt-in checks skipped. The signed source commit is 667ae7a9d08f93328e5c7f232e4cf1703e079c7d. Governed **v1.113.30** passed source/versioned application, browser/accessibility, dependency/image security and all five RPM build/install gates. The release commit and tag are verified. Independent image signature/provenance and all five RPM checksum/provenance checks passed. **v1.113.30 is deployed** at Helm revision **179**, image digest `sha256:f0e28a090b89e9ae1f1d6a94ec069ff94a137773021ec1b1cf861f802a0d78aa`. Web/outbox/AI are ready with zero restarts; retained Helm test, health/readiness, public API and Access checks passed. The pre-upgrade backup restored 131 public tables and 322 tickets at unchanged schema head 20261011_0118. PostgreSQL/uploads storage identities are preserved. [Delivery evidence](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261011-theme-interface-delivery.json). Following explicit user approval, 17 older releases and 38 older tags were removed; only verified v1.113.30 remains. Source commit history and GHCR images are preserved. [Design and review](Theme-and-Interface-Review).

## Complete AI drafts and authenticated mobile attribution — 2026-10-11

B-427 fixes the confirmed draft-to-form omission: rich draft fields remain server-side and transfer by an owned run reference, avoiding URL truncation. CI selections come from supplied evidence and are reauthorized on open; owning teams must be eligible. Planned timestamps use the requester profile timezone and convert to the existing UTC form convention. Incomplete drafts list missing fields. Risk remains calculated; no ticket is created before normal human submission. Explicitly named visible CIs are retrieved ahead of generic inventory matches; conflicting draft source selections are rejected. The full local suite passed (1,700 tests); explicit desktop/mobile Chromium checks verify all fields, CI chips and submission. The narrow-screen lifecycle bar now scrolls internally.

B-426 stores authenticated mobile origin on comments and record activity, shows an iOS badge alongside AI-assisted, and returns source metadata to API clients. Migration 20261011_0118 adds nullable columns to preserve existing records; migration preservation/idempotency and forged-header negatives passed. The signed **v1.113.29** release is deployed at MicroK8s Helm revision **178**. Source and versioned application/security/browser checks, all five RPM targets and independent checksums/provenance passed. The pre-upgrade backup restored 131 tables and 321 tickets at schema head 20261011_0118. Web/outbox/AI are ready on the verified image digest with zero restarts; retained Helm test, public API, health/readiness, Access and storage identity checks passed. The approved live Google Gemini draft-only test selected the correct CI and team, returned profile-timezone dates and all three plans, and retained them in the review form. No ticket was created; temporary conversations were removed. [Delivery evidence](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261011-serviceops-delivery.json).

## Attachment deletion accountability — 2026-10-11

B-425 requires a deletion reason and preserves a deleted notice with the original comment. The ticket event retains filename, reason, actor/time and a versioned comment reference, without modifying the original comment or requiring a migration. File bytes are removed after the deletion event commits. Invalid reasons and denied permissions preserve the file; failed commits roll back; unexpected failures are logged with sanitized user feedback. Threaded comment notices and API metadata are escaped/serialized normally. Browser checks at 1440px and 390px passed with keyboard and CSRF enabled. Included in signed v1.113.29, deployed at Helm revision 178; source and release checks, migration/rollout, health, public API and Helm smoke acceptance passed.

## Native ticket information parity — 2026-10-10

B-424 fixes the API omission confirmed for **INC0010559**: its stored CI link now appears in the authenticated ticket response, with a usable rack destination. The versioned detail contract exposes authorized Web UI information: record fields, CIs/services, governance and reviews, SLAs, approvals, tasks, related records, status updates and event history. Ticket lists stay compact; create/update responses retain details. Tenant, role, scope, related-record visibility and CI-class checks remain enforced. No schema migration.

The iOS ticket view adds expandable sections, exact rack navigation, visible retry feedback and server-authorized edit/state controls. Legacy responses still decode. **31 backend regressions**, the simulator build and decoding checks passed. A synthetic SwiftUI [component capture](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/ios-ticket-information-component.png) was visually checked; physical-device and VoiceOver acceptance remain pending.

Earlier MicroK8s revision **176** was the local acceptance deployment, built from governed **v1.113.25** plus this isolated API change. A fresh dump restored successfully (131 tables, 321 tickets); scratch DB and verification credentials were removed. Public authenticated ticket/details/rack calls return 200, anonymous API access returns 401, website Access returns 302, health/readiness and retained Helm test pass, and all three workloads are ready with zero restarts. Schema and PVC identities are preserved. Reviewed backend source published in commit `b869d69`; local regression checks passed (406 tests, plus 13 detail/error tests after the review adjustment). This temporary candidate was superseded by governed releases; current runtime is verified v1.113.29 at revision 178. The results below retain the earlier acceptance history. [Evidence](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/ios-ticket-details.json). [Client/API guide](Native-Ticket-Details).


## Governed release and prior deployment — 2026-10-10

Professional web themes and the previously accepted mobile rack API are published in **v1.113.25**. Signed source/release commits and tag are GitHub Verified. Governed QA passed: 1,674 application tests, 100 browser checks and two administration regressions; all five RPM build/install targets and their stable checksum assets passed. Independent image provenance verification succeeded.

MicroK8s Helm revision **175** uses the exact release chart and GHCR digest, superseding revisions 171–174. Web/outbox/AI are ready with zero restarts, health/readiness return 200, migration head is unchanged, Helm smoke test passed and public Access returns 302. Backup restore and original PVC identities were verified. Live server rendering confirmed Navy, Slate and Forest. Authenticated public-browser theme acceptance was not repeated. [Release/deployment evidence](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/web-themes-v1.113.25.json). Earlier acceptance images and releases below remain historical evidence.

## Professional web themes — 2026-10-10

B-421 adds Executive Navy, Slate and Forest alongside Classic Light, Dark and Match system. Accessible radio cards reuse account preference persistence; no schema migration. Palette changes retain semantic status colors and existing accessibility settings. Eight targeted functional/browser regressions passed at desktop and 390px widths; an additional five-test run verifies contrast, keyboard selection and persistence. The acceptance image adds only theme files to the previously accepted rack image, excluding unrelated working-tree edits. MicroK8s revision **172** is accepted: fresh restore-tested backup, unchanged schema head, ready web/workers, passing Helm test, HTTP 200 health/readiness, public Access 302 and preserved PVCs. [Evidence](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/web-themes.json). Earlier deployments below remain historical.

## iOS server rack view — 2026-10-10

B-420 adds front/rear rack elevations from recorded capacity and placements, selected-server highlighting, device details, and explicit warnings for missing or overlapping positions. The read-only rack API enforces tenant and CI-class permissions; unmarked space is not presented as proof of an empty rack. No schema change.

Verification: 26 backend tests, the iOS build, placement checks and a SwiftUI component render passed. The live authenticated rack route returned four readable devices; unauthenticated access returned 401. MicroK8s revision **171** was accepted, with a restore-tested backup, passing Helm test, healthy web/workers and preserved storage. Physical-device navigation/accessibility acceptance remains pending. This is a local acceptance image, not a new governed release. [Evidence](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/ios-rack-view.json). [Component render with test placements](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/ios-rack-component.png).

## iOS information workspace — 2026-10-10

B-419 adds grouped navigation, searchable asset details and ServiceOps connection information. The mobile CMDB response uses existing fields, preserves tenant/class read policies, excludes arbitrary attributes and supports older iOS clients. No migration change. The iOS build and legacy/rich-response decoding checks passed; 25 backend regressions passed. The local acceptance image is deployed at Helm revision **170**, with a restore-tested backup, healthy web/workers and passing Helm/Access checks. This supersedes revision 168/169 as current runtime state; no new governed release or GitHub publication is claimed. Final visual/accessibility and physical-device acceptance remain pending. [Evidence](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/ios-assets-workspace.json).



## Governed-release deployment history — 2026-10-10

ServiceOps **v1.113.21** is deployed to MicroK8s in namespace `operations`, Helm revision **168**, using the chart from the same release and a provenance-verified image pinned by digest. Web, outbox worker and AI worker are ready with zero restarts. Health/readiness returned HTTP 200; migrations and the retained Helm test passed; public Cloudflare Access returned HTTP 302. PostgreSQL, uploads and backup PVCs were preserved.

The pre-upgrade dump was restored into a disposable database: 131 tables, 21 tickets and migration head `20261009_0117` verified; the scratch database was removed. Existing configuration warning: `API_TOKEN_PEPPER` falls back to `SECRET_KEY`. Authenticated production browser/SSO journeys were not rerun. [Deployment evidence](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/microk8s-v1.113.21.json). Earlier release and deployment results below remain historical evidence.

Started 2026-10-09; finalized 2026-10-10 (Asia/Tokyo). Scope: B-416–B-418, authorized review corrections and administration UI improvements. No schema change. GitHub publication was authorized on 2026-10-10 and completed as v1.113.13; live deployment was explicitly authorized and verified on 2026-10-10.

## Design and execution

| Step | Dependencies | Outcome | Status |
|---|---|---|---|
| 1. Reproduce | Current source and disposable database | Three isolated failing regression cases; review evidence | Complete |
| 2. Correct contract behavior | Step 1 | Retain selected references; stream/filter contracts with bounded rendered results; keep recipient-less notices retryable | Implemented |
| 3. Improve authority administration | Existing tenant/role/audit policies | Assigned users only; searchable Add user dropdowns and per-user removal; independent executive quorum changes | Implemented |
| 4. Preserve save context | Explicit validated section and group panel | POST/redirect/GET to the same page, open panel, visible accessible success message; no dependence on Referer | Implemented |
| 5. Verify | Steps 2–4 | Regression/security/full-suite checks, desktop/mobile browser and accessibility evidence | Complete |
| 6a. Publish governed release | Step 5, signed app and companion documentation commits | GitHub quality/security/browser gates, signed GHCR provenance and SBOM, RPM assets, stable release | Complete: v1.113.13 |
| 6b. Deliver locally | Step 5, fresh restore-tested backup, immutable image, idle Helm release | Helm --wait without --atomic; retained PVCs; migrations/readiness/workers/public access/log checks | Complete: Helm revision 167 |
| 7. Close and clean | Verified results | Current backlog status and evidence; remove confirmed temporary artifacts; preserve credentials, data, backups and historical requirements | Complete |

## Administration UI convention

Permission assignment screens show assigned people, with searchable dropdowns to add eligible users and explicit removal controls. Do not enumerate every user with a Grant/Reject toggle. Keep role-level permission matrices where they express role policy rather than user assignment. Incremental changes preserve other assignments and approval rules. Save actions retain the originating page and open editor/group context and show a clear success confirmation; errors remain visible. Validate return targets on the server.

## Acceptance evidence

Local focused validation: 64 passed, 2 environment-gated skips. Localization and regression gate: 53 passed. Real Chromium at 1440×1000 and 390×844: 2 passed with CSRF enabled, keyboard picker selection, assignment/removal, same-page group save, visible confirmation in the viewport, no page errors, no horizontal overflow, and no axe WCAG A/AA violations on CCB/executive pages. Production-image Python 3.14 smoke: login and CCB/executive/contracts routes passed against disposable SQLite with external networking disabled. Ruff, JavaScript syntax, generated localization inventory, Helm lint and document anchor checks pass.

The first complete local Python 3.12 run recorded 1,640 passes, 135 skips and one stale generated localization source failure; source.json was regenerated and its focused gate passed. The first Python 3.14 container run recorded 1,638 passes, 137 skips and one stale generated dark-theme failure after the confirmation styles changed; dark.css was regenerated. The final clean Python 3.14 container suite passed: **1,640 passed, 137 environment-gated skips, 15 warnings**, with two workers and external networking disabled. The 100-executive cap regression is included. These intermediate runs are retained as historical diagnostic evidence and are not claimed as fully passing.

Pre-upgrade backup: serviceops-backup-review-20261009:/backups/serviceops-20261009T131054Z.dump. Restore into disposable serviceops_review_restore_20261009 succeeded: Alembic 20261009_0117, 131 public tables, 21 tickets, 8 users; the test database was dropped. PostgreSQL, uploads and backups PVC UIDs were recorded before upgrade.

Production user data is excluded from mutation tests. External-provider, authenticated public-browser/SSO and other environment-gated tests remain separate verification gaps.

## Continuing work

[Current outstanding work](Backlog) retains unresolved requirements and verification gaps. [Historical engineering and AI plans](Engineering-Reference) remain reference evidence; previous dates, release versions and estimates do not represent current deployment state.

## Governed GitHub publication

Published [v1.113.13](https://github.com/awijesundara/ServiceOps/releases/tag/v1.113.13), release commit `984653a3bb03a383da96015640c8a379794e4eb4`. GitHub verified the application, documentation and workflow-generated release commit signatures. [Quality gate](https://github.com/awijesundara/ServiceOps/actions/runs/37995723972), [CodeQL](https://github.com/awijesundara/ServiceOps/actions/runs/37995724136) and [governed release](https://github.com/awijesundara/ServiceOps/actions/runs/37996262824) completed successfully. Release validation: 1,640 passed, 137 environment-gated skips; browser journeys 100 passed, 6 skips; new desktop/mobile administration tests 2 passed. All five RPM targets passed build/install checks; downloaded RPM SHA-256 sidecars and build attestations were independently verified. GHCR image signing, SLSA provenance and CycloneDX SBOM gates passed; image attestation was independently verified. See [structured release evidence](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/governed-release.json) and [downloaded checksums](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/release-artifact-checksums.json).

The initial hosted quality attempt and rerun failed before testing because Docker Hub rate-limited Python pulls and PostgreSQL registry authentication timed out. CI now uses Google's public registry mirror with unchanged pinned digests; the mirror returned the exact Python and PostgreSQL manifests. The first notes CI run found logs excluded by the generic ignore rule; the referenced final passing logs were explicitly committed and subsequent checks passed.

The hosted Kubernetes deployment workflow was skipped. The user subsequently authorized direct local MicroK8s deployment, verified below. Older GitHub releases/tags remain unchanged in this deployment-only request.

## Historical MicroK8s deployment — v1.113.13

The user explicitly authorized deployment on 2026-10-10, resolving the earlier automatic approval rejection. ServiceOps v1.113.13 is deployed in namespace `operations`, Helm revision **167**, using the chart extracted from immutable tag v1.113.13 and image `ghcr.io/awijesundara/serviceops-server@sha256:40c8c8f4445bfcbc8b4e6c9919d4bd90f85061b58b5933e44e8aeecaaebfe570`. Helm upgrade used --reuse-values and --wait, without --atomic. Environment values were updated locally; no new GitHub publication was requested in this deployment turn.

Fresh backup: `serviceops-backup-pre-11313-20261010:/backups/serviceops-20261009T225640Z.dump`. The isolated restore succeeded with migration `20261009_0117`, 131 tables, 21 tickets and 8 users; its scratch database was dropped. Initial rehearsal connection-format failures were corrected before upgrade. Migration hook completed; web, outbox worker and chart-enabled AI worker each run one ready replica, with the exact verified image and zero restarts. Full logs from all new pods and their init containers had zero error/critical/traceback/HTTP 5xx matches. `/health` and `/ready` returned 200; retained Helm test succeeded, including database, migrations, audit encryption, uploads and worker checks. Public Cloudflare Access returned 302. Live ticket/user counts remain 21/8.

PostgreSQL, uploads and backup PVC identities are unchanged and Bound. The previous local candidate was never deployed. Authenticated public-browser/SSO journeys were not rerun against production; the release's hosted desktop/mobile and administration accessibility gates passed. See [structured deployment evidence](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/microk8s-deployment.json).

Cleanup: duplicate active backlog rows consolidated into 234 unique historical/current IDs; previous requirements and stable anchor destinations retained in the single frozen history file. Disposable restore Jobs and QA image removed; source caches and temporary build/export scripts cleared. The verified backup, production data, credentials and final acceptance image remain available. Administration UI convention was saved in the user-requested memory update note.

Final raw evidence: [Python 3.14 suite](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/python314-suite.log), [desktop/mobile browser](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/browser.log), [focused regressions](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/focused.log), [localization](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/localization.log), [immutable image](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261010-serviceops-review/acceptance-image.json). Live /health and /ready are HTTP 200 and public Cloudflare Access returns HTTP 302 for the deployed v1.113.13 release.

# UI and usability review — 2026-10-29

The user reported the email-notification border at `/preferences#notifications` and requested a review of every page. This review uses an isolated application with synthetic records for browser evidence. The public URL is protected by Cloudflare Access; isolated browser screenshots do not establish authenticated public-provider completion.

## Design and corrections

- Email settings use one rounded frame, equal internal gutters and inset dividers. Remove the extra fieldset border and the final row divider; keep native fieldset/legend and disabled-group semantics. Switch labels retain a compact track and a 44px touch target.
- Display preferences, email choices, existing chat-channel actions and new chat destinations have independent forms. The misleading general Save button is absent from Notifications; a partially entered chat URL cannot block an email save. Notification and display saves return to their original allowlisted category with the existing accessible confirmation.
- Preferences implement an accessible tablist with selected state, associated panels, roving focus, orientation-aware arrows, Home/End and fragment-change synchronization. A direct notification link no longer scrolls its heading underneath the shell. The font-size percentage updates as its slider moves. Short mobile categories no longer stretch the navigation row.
- Administration notification-provider forms have no fixed height cap or opacity/visibility animation. Their complete event choices, proxy fields and Save action remain reachable. Native disclosure markers show whether a provider is open; narrow forms stack labels and header actions.
- The CI permission editor used `cell.update`, which resolves to the dictionary method in Jinja. Consequently denied Update permissions appeared checked. Use explicit dictionary values, align the header/body columns, give every editable cell a class/role/action name, and display administrator access as the existing non-editable “Always allowed” behavior. A rendered-form save-roundtrip regression verifies that denied updates stay denied. Existing stored grants are not inferred to be incorrect or automatically rewritten. Saving editable grants also preserves the read-only administrator row.
- Add missing accessible labels to the automation ticket selector, retention-day fields, improvement status, ticket-category service offering and incident/enterprise relationship controls. Align retention-policy table headings with their actual settings cells.
- Scrollable table panels become keyboard focusable only while overflowing, with a visible inset focus ring and resize/content-size synchronization. Preserve existing focus semantics. Page-entry motion moves vertically rather than briefly creating horizontal page overflow.

No schema, migration, notification-routing policy, external-service configuration or production sample records are introduced. Authentication and server authorization remain in force.

## Validation and acceptance

The inventory covers **261 GET route families**. The main audit exercised **140 HTML endpoint families / 250 page variants** at 1440px light, 390px light, 1280px dark and 390px dark: **1,000 combinations passed**, with no axe findings, page-width overflow, clipped forms or JavaScript page errors. Separate account/requester/manager checks passed **78 combinations**, and MFA challenge checks passed **2** more: **1,080 page checks** total. Login, valid password recovery and MFA challenge pages supplement the main authenticated inventory. JSON/binary endpoints, compatibility redirects and external authentication are distinguished in the inventory. [Coverage summary](docs/evidence/ui-review-20261029/coverage-summary.json), [route inventory](docs/evidence/ui-review-20261029/route-inventory.json), [main browser evidence](docs/evidence/ui-review-20261029/browser-audit.json), [role evidence](docs/evidence/ui-review-20261029/account-role-audit.json).

Additional checks: **23** shared interface/theme/project browser tests, **8** focused preference/provider/permission browser tests (preference saves with CSRF enabled), **4** final geometry/keyboard-scrolling checks, **17** focused functional/design-system checks, **14** permission-preservation/cache checks, **5** existing CI policy checks, and **51** localization tests passed. Checks overlap intentionally where a shared component has both geometry and workflow requirements. The stale source catalog detected by the first full run was regenerated, preserving existing translations and English fallback for new labels. Python requirements audit reports no known vulnerabilities; OS-image advisories are not assessed by that result. Lint, JavaScript syntax, generated interface/dark assets, supply-chain policy, Helm lint and migration safety (zero changed migrations) passed.

The final clean full regression suite passed: **2,390 passed, 261 optional checks skipped**, with 46 warnings, in 714.33 seconds. [Full test log](docs/evidence/ui-review-20261029/full-tests.log). Accepted on local MicroK8s **Helm 275**, version **1.114.6**, with the immutable temporary UI candidate. Source and documentation remain unpublished; no GitHub pipeline is requested.

## Evidence and limits

The opt-in whole-product browser audit inventories every GET route, discovers internal page links and parameterized page families, and distinguishes HTML pages from JSON/binary endpoints, compatibility redirects, external authentication and unavailable record states. Browser checks cover light/dark desktop and phone layouts, axe WCAG 2.1 AA rules, page overflow, clipped forms and JavaScript errors. Separate checks exercise requester/manager and account-recovery screens, preference save/reload, mute preservation, keyboard navigation and theme behavior.

Synthetic AI results and paused external-sync records exercise their UI only; no external provider, model output quality, notification receipt or real import completion is claimed. The review is bounded to discovered/seeded states and does not establish that every possible tenant configuration or record state is defect-free.

## Visual evidence

All screenshots below contain isolated synthetic test data, not production records.

- [Notification settings, desktop light](docs/evidence/ui-review-20261029/screenshots/notifications-1440-light.png)
- [Notification settings, phone dark](docs/evidence/ui-review-20261029/screenshots/notifications-390-dark.png)
- [Font-size feedback and mobile forms](docs/evidence/ui-review-20261029/screenshots/forms-390-light.png)
- [Aligned permission matrix](docs/evidence/ui-review-20261029/screenshots/ci-permissions-1440-light.png)
- [Phone permission-table access](docs/evidence/ui-review-20261029/screenshots/ci-permissions-390-dark.png)
- [Complete provider configuration on a phone](docs/evidence/ui-review-20261029/screenshots/provider-Google-Chat-390.png)

## Local acceptance delivery

- Image: `localhost:32000/serviceops-server@sha256:794d3c0aff6cc8e9d57235053f1841495958d2cf1bcdf32c0b41fec824c68141` (temporary candidate, not a governed release).
- Helm **275**, chart/app **1.114.6**, deployed through `helm upgrade --wait` after server dry-run validation; no automatic rollback.
- Fresh PostgreSQL backup `serviceops-ui-20261029-final-backup:/backups/serviceops-ui-20261029-final.dump` restored successfully into a scratch database: schema `20261028_0147`, 492 tickets and 184 public tables; scratch database removed. [Restore evidence](docs/evidence/ui-review-20261029/backup-restore.log).
- All four deployments ready; all five application/edge containers have zero restarts. Full logs from each new container contain no ERROR/CRITICAL, traceback or HTTP 5xx markers.
- All **18** changed runtime-file hashes match the tested/built source. `/health`, `/ready` and `/live` return **200**; readiness includes database, migrations, audit encryption, uploads and the worker. The retained Helm test succeeded.
- Schema remains **20261028_0147**. **492 tickets and 1,068 users** remain present. All **six PVC UID/bound-volume identities** are unchanged and bound.
- Public `/`, preferences and `/metrics` retain Cloudflare Access **302** redirects. OpenAPI remains **200**; unauthenticated ticket API access remains **401**.
- Canonical k8s image/digest and backup-reference values are updated; unrelated working-tree changes, including the presentation, remain intact. No version file was changed, and no GitHub commit, push, tag or pipeline was performed.

[Acceptance results](docs/evidence/ui-review-20261029/acceptance.json) · [Runtime source/readiness evidence](docs/evidence/ui-review-20261029/runtime.log) · [Helm test](docs/evidence/ui-review-20261029/helm-test.log) · [Deployment](docs/evidence/ui-review-20261029/deployment.log).

Authenticated browser acceptance used isolated data. The deployed runtime files, health, storage, data and public boundaries were verified live; an authenticated session through the external Cloudflare/identity-provider flow was not exercised.

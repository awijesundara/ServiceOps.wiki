# Updates without a visible play/pause button — 2026-10-25

Removed the user-rejected play/pause button, the empty control container, associated labels, CSS sizing rules and unused size token. The rolling Updates line now uses the freed width. Initialization no longer depends on finding a control container, so multiple notices continue rotating every four seconds. Position remains visually hidden for assistive/testing state only.

Hover, keyboard focus, document visibility and page-navigation suspension remain. Reduced-motion preferences suppress automatic rotation. Left/Right arrows browse updates and Space on the focused headline toggles a persistent pause with a polite announcement. Long headline links/tooltips, no-JavaScript fallback, single-notice behavior, empty-strip omission, notice privacy, service summary and calendar behavior are preserved.

Five browser scenarios pass across employee/admin desktop light, phone dark and tablet dark with touch emulation. They assert no visible button/control container, four-second rotation, keyboard browsing/persistent pause, hover/focus suspension, reduced motion, stable geometry, links, long/single/empty notices, no-JavaScript fallback, no page overflow and axe accessibility. Nineteen functional checks pass for generated assets, role-scoped Home, service notice privacy/limits/empty states and the shared component contract. Syntax, generated output, Ruff, whitespace and Helm lint pass. Screenshots use isolated synthetic records.

## Local MicroK8s acceptance

Accepted as Helm **257**, image digest `sha256:3f5d578bf09c74f17bac3e811bf4702896ffcff7bace46ee299257e75bc9fb8d`. Backup `serviceops-20261024T170505Z.dump` restored with 183 tables, 490 tickets, 50 work items, four projects and schema `20261023_0143`. All four deployments are ready; migration completed; health/readiness return 200; retained Helm test succeeded; public Access returns 302. Complete logs from five new application containers contain no ERROR/CRITICAL/traceback entries. Six bound PVC identities and role/group hashes are unchanged.

Twenty-seven runtime source hashes match the workspace; six served CSS/JavaScript files match on-disk bytes and the generated-source check passed in the deployed pod. Read-only role-specific Home/status and calendar/reference rendering passed. Live admin Home renders two headlines with no play/pause button or control container. Public authenticated browser SSO was not repeated.

[Machine-readable evidence](docs/evidence/20261025-no-pause/acceptance.json). Synthetic screenshots: [desktop](docs/evidence/20261025-no-pause/home-admin-1440.png), [tablet](docs/evidence/20261025-no-pause/home-admin-768.png), [phone](docs/evidence/20261025-no-pause/home-employee-390.png).

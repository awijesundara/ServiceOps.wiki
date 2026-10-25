# Approval interface repair — 2026-10-24

The reported approval queue stretched decision buttons to the summary height, placed the list 18px beyond the pending panel, and truncated chain names. A page-scoped responsive layout aligns panels and 40px controls, wraps long names, and stacks phone actions. Direct and delegated forms preserve existing authorization and decision routes. Comments, pagination and history controls have explicit accessible semantics.

Validation: 75 functional approval/localization regressions and four Chromium scenarios passed (1728px light, 1280px dark, 768px light, 390px dark), including axe WCAG checks, geometry, no document overflow and actual decision persistence with CSRF enabled. Ruff, generated dark CSS and diff checks passed.

Screenshots use isolated synthetic test records, not production records: [before desktop](docs/evidence/20261024-approval-interface/before-desktop.png), [after desktop](docs/evidence/20261024-approval-interface/after-desktop.png), [after phone](docs/evidence/20261024-approval-interface/after-phone.png).

Acceptance candidate: private local registry digest `sha256:f8efea8728994efce19b3f32bb091e98fbc464244b830e2e8cf51dd13ca3c052`. Fresh backup `serviceops-20261024T113616Z.dump` restored successfully: 183 tables, 489 tickets, schema `20261023_0143`, 50 work items and 4 projects. Live health/readiness returned 200, authenticated request-context rendering passed, all four deployed template/style/catalog hashes matched source, and public Cloudflare Access returned 302. No production decisions were submitted; public authenticated browser/SSO was not repeated. Helm revision **246** completed with status **deployed** before the retained health test ran and succeeded. Web, outbox, AI and event deployments are ready; recent new-pod logs have zero ERROR/CRITICAL/Traceback markers. PostgreSQL, uploads and backup PVC UIDs are unchanged and Bound.

Source and wiki updates remain local and unpublished.

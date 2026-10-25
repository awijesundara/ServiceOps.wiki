# Slim rolling updates — selected preview B — 2026-10-25

The user reviewed three isolated previews and selected B: a compact service-status row with a thin updates line underneath. This supersedes the large rotating-card presentation from Helm 255.

## Implementation

The existing service health summary and View all remain above one linked headline. Updates roll upward every four seconds. Shared tokens define a 36px minimum news strip, 28px pause control and 44px coarse-pointer control. Long titles/timestamps use single-line ellipsis without expanding the strip; full text is available through the link, accessible content and title tooltip. There is one visible pause button, matching the preview. Left/Right arrow keys on a focused headline browse notices manually and announce the selected update politely.

Explicit pause, hover/focus suspension, hidden-document/page-navigation handling and reduced-motion defaults remain. One notice omits rotation controls. Without JavaScript the first linked headline and View all are usable. Empty/unavailable states remain unchanged. No query, permission, publication, timezone, schema or calendar behavior changed. The full service-status detail page retains its readable multi-line notice list and potential-impact wording.

Maintained source is `design_system/components.css`, `tokens.json`, `notice-cards.js` (retained compatibility filename), the employee overview and compact headline partial. The existing builder generates runtime CSS/script and pytest checks currentness; dark styles were regenerated.

## Validation

Five Home browser scenarios cover employee/admin desktop light, phone dark and tablet dark layouts, four-second rotation, explicit pause, hover/focus suspension, keyboard browsing, reduced motion, stable height, links, axe accessibility and no document overflow. Additional tablet checks exercise long single-notice ellipsis, missing rotation controls and a no-JavaScript context. Real coarse-pointer phone/tablet runs verify accessible touch targets without a tall card area. The complete component stays below 110px for desktop/tablet and 145px on phone in the checked layouts. Four cross-module browser scenarios cover 56 page/layout combinations. Eighteen functional regressions cover service-notice privacy/limits/empty states, employee Home and generated component contracts. Syntax, generators, Ruff, whitespace and Helm lint pass. Screenshots contain isolated synthetic data.

## Local MicroK8s acceptance

Accepted as Helm **256**, image digest `sha256:ff93095b0dd639f8ffda04f9ca4e13ce14e371c6f28ffa12b483809c55e96365`. Backup `serviceops-20261024T165530Z.dump` restored with 183 tables, 490 tickets, 50 work items, four projects and schema `20261023_0143`. All four deployments are ready; migration completed; health/readiness return 200; the retained Helm test succeeded; public Cloudflare Access returns 302. Complete logs from all five new application containers contain no ERROR/CRITICAL/traceback entries. Six bound PVC identities and role/group assignment hashes are unchanged.

Twenty-seven runtime source hashes match the workspace; six served CSS/JavaScript files match on-disk bytes and the generated-interface check passed inside the deployed pod. Read-only Home/status rendering passed for all four existing roles. The live admin Home renders two compact headlines with the selected Updates markup and no card navigation. The shared calendar/reference still renders. Public authenticated browser SSO was not repeated.

[Machine-readable evidence](docs/evidence/20261025-slim-feed/acceptance.json). Synthetic screenshots: [desktop](docs/evidence/20261025-slim-feed/home-admin-1440.png), [tablet](docs/evidence/20261025-slim-feed/home-admin-768.png), [phone](docs/evidence/20261025-slim-feed/home-employee-390.png).


## Empty updates confirmation — 2026-10-25

Confirmed the existing server-side `feed_total` guard omits the entire Updates strip when there are no affected published services or authorized current/upcoming notices. No label, controls, border or blank strip is rendered; the service-health summary stays visible. Added employee/admin regressions including an expired notice, and a browser assertion that the remaining status area is below 70px with no feed elements. Fifteen functional checks and the focused browser scenario pass. The deployed template hash matches the verified local template (`77e13e8414cae377c7aeb0d84582a2bf3fda8401ceecfd90f6f99739aa0f754f`). Product code already behaved as requested, so no runtime change or new deployment was required.

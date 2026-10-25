# Populated dashboard section spacing — 2026-10-24

The previous design-system delivery did not compose dashboard panels in the shared stack. Assigned work had no separation from the SLA row; that row retained an independent bottom margin. Empty-SLA browser data hid this composition gap. This was a verification gap in the earlier claim, not proof of consistency across all dashboard states.

## Correction

Dashboard work panels now live in the reusable `ui-stack`. Its gap is the central `--section-gap` (20px); SLA row gaps use the same token, and nested section margins are reset. Removed the old fixed dashboard gap/bottom margin from `static/app.css`. A single SLA card spans the row. Set panel min-width to zero and wrap dashboard tables in the shared scrolling container so compact or narrow populated data does not enlarge the page.

Panel heading information icons are aligned using the shared 8px gap with their prior inline margins removed. Their explanations are translated and exposed through accessible labels. Shared source remains `design_system/components.css`; generated controls and dark styles have been rebuilt. The CSS ownership guard now rejects new fixed gap/margin declarations on shared stack/dashboard composition selectors.

## Validation

A new browser test seeds two assigned incident tickets with real TaskSLA rows, one breached and one within the risk horizon. It measures section gaps, card gaps, icon gaps, full-width single-card behavior, page overflow and axe accessibility in desktop light, compact dark, phone touch and tablet dark touch. Each run checks both cards, risk-only, breached-only and no SLA cards (16 populated/conditional page states). Four runs pass. An intermediate compact single-card overflow was corrected before acceptance.

The existing 14-route/four-layout browser audit also passes (56 page/layout combinations). Fifteen functional checks cover generated output/ownership, macro safety, authorization, employee Home and approval UI; the contract suite is repeated after final guard changes. Ruff, generated-style checks, Helm lint and whitespace checks pass. Screenshots contain synthetic test data.

## Local MicroK8s acceptance

Accepted as Helm **253**, image digest `sha256:f1e4c7a01097856cd609f6925c9e5e4c8febc4099b44b4b96cc371e7c2846efe`. Backup `serviceops-20261024T133717Z.dump` was restore-tested with 183 tables, 489 tickets, 50 work items, four projects and schema `20261023_0143`. All four deployments are ready; migration completed; health/readiness return 200; the retained Helm test succeeded and public Cloudflare Access returns 302. All five current application container logs contain no ERROR/CRITICAL/traceback entries.

Six bound PVC identities and role/group assignments are unchanged. Twenty-two runtime source hashes match the workspace; four served CSS files match on-disk bytes. Read-only live Home/status rendering passed for all four existing roles. Admin Home renders the shared stack with one populated SLA card, and the protected component reference still renders. Public authenticated browser SSO was not repeated.

[Machine-readable evidence](docs/evidence/20261024-dashboard-spacing/acceptance.json). Synthetic populated-dashboard screenshots: [desktop light](docs/evidence/20261024-dashboard-spacing/1440-light.png), [compact dark](docs/evidence/20261024-dashboard-spacing/1280-dark.png), [phone touch](docs/evidence/20261024-dashboard-spacing/390-light.png), [tablet dark touch](docs/evidence/20261024-dashboard-spacing/768-dark.png).

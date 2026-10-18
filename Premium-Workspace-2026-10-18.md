# Screenshot-aligned Premium project workspace — 2026-10-18

The requested project layouts retain the **dark ServiceOps sidebar**, branding and theme system. Accepted on local MicroK8s **Helm 224**, version **1.113.50**, schema **20261018_0133**.

## Technical design analysis

| Area | Implementation and state |
| --- | --- |
| Summary | Actual weekly metrics, status donut, priorities/types, privacy-aware avatars and activity |
| Timeline | Dense issue/status/start/due columns, recursive hierarchy, derived parent dates, avatar bars, dependency curves and drag/resize proposals; explicit review/apply |
| Saved plans/structure | Persistent multi-project scope, custom portfolio levels linked to a combined work tree, deduplicated progress, saved views and revision checks |
| Program board | Teams, hours/points capacity, iterations, drag/native allocation, warnings, conservative auto-allocation and named scenarios; dependency-safe dates within each iteration |
| Automation | Typed trigger/condition/branch/action editor, preview and execution audit; current owner permissions, per-rule savepoint rollback, recursion suppression and 1,000-action event budget |
| Forms/pages/reports/shortcuts | Typed visual intake, immutable answer snapshots on work-item detail/API and clones, revision-checked sanitized Markdown, actual creation/resolution/lead-time reports and safe links |
| Release tracks | Continuous/bundled explicit migration admission, monthly windows, immutable-image retry and deliberate recorded operator override |
| IP restrictions/insights | Install CIDRs with current-client/stale-write guards and trusted client identity; clearly defined rolling audited-actor counts |
| Sandboxes | Private synthetic-only PostgreSQL/uploads/secrets/web/worker; dedicated controller and fixed pool, TTL/delete, blocked outbound integrations and clean reuse |
| Cluster authorization | Owner-approved Node/RBAC on both control planes, scoped controller role verified at each endpoint, periodic fail-closed permission checks; temporary maintenance removed |

Twelve additive tables were introduced in migrations `20261018_0132` and `20261018_0133`. Existing tenant/project rules, audit services and scheduling fingerprints remain authoritative. Plan commands require current revisions; application of dates is transactional and rejects stale work/dependencies. The final program regression applies sequential dependency dates within an iteration rather than assigning every work item the entire iteration span.

## Accepted evidence

- **2143 passed, 199 skipped** in the full final-source suite. Skips cover optional integrations/browser/PostgreSQL configurations; the relevant browser and PostgreSQL suites were separately enabled.
- **29 browser checks** across existing/new journeys, desktop/phone and light/dark. The seven new workspace screens plus four administration screens received **36 layout/accessibility checks**; intake and date-edit flows were also exercised.
- **22 PostgreSQL checks** including additive migration round trips and stale/concurrent planning commands; **60 final focused checks** cover the last constraints, audit, performance and localization changes.
- Fresh backup `serviceops-premium-rbac-backup-20261018` restored successfully in `serviceops-premium-rbac-restore-20261018` before the final Helm upgrade.
- **91 changed runtime hashes** match the deployed immutable candidate. Health/readiness, web/workers/controller, retained Helm test and recent new-pod logs passed. Public API OpenAPI returns 200; the website retains the intended Cloudflare Access redirect.
- Production remains **487 tickets, 1068 users, 4 projects and 50 work items**. Database/uploads/backup PVC identities are unchanged. Schema has **181 tables**.
- Live sandbox: **0 tickets, 1 user, 2 synthetic projects, 14 work items**; production PostgreSQL/Internet connections denied, DNS allowed. Real program allocation/review/apply changed 14 synthetic work items with zero dependency conflicts. Production Secret/deployment/PV access denied; only the intended sandbox/pool permissions allowed.
- Both temporary live environments were deleted. Reusing the same slot removed the previous database marker and nested upload. Both control-plane endpoints and **32 configured workloads** passed the RBAC verification; scaled-to-zero workloads remain intentionally stopped.

[Machine-readable acceptance](docs/evidence/premium-20261018/acceptance.json) · [Sandbox lifecycle](docs/evidence/premium-20261018/sandbox-lifecycle.json) · [RBAC matrix](docs/evidence/premium-20261018/rbac-acceptance.json).

Production browser sign-in was not exercised. Normal-login browser QA used isolated SQLite; deployed PostgreSQL/domain, network and sandbox checks are separate evidence. No GitHub publishing or version bump was performed.

## Interface previews

These are synthetic browser-QA screens, not a signed-in production session.

![Project summary](assets/screenshots/premium-20261018-summary.png)
![Hierarchy timeline](assets/screenshots/premium-20261018-timeline.png)
![Combined portfolio structure](assets/screenshots/premium-20261018-structure.png)
![Program board](assets/screenshots/premium-20261018-program.png)
![Automation builder](assets/screenshots/premium-20261018-automation.png)

## Limits and remaining work

[Usage and bounded contracts](Project-Planning) · [Capability inventory and remaining Jira/JSM work](Jira-Premium-Assessment). Team/iteration capacity is not a leave calendar or optimal solver. Scenario restoration changes plan proposals; dates require explicit review/apply. Reports do not provide a control chart. Multi-project release visibility is not a new shared release lifecycle. Automation lacks scheduled/external actions and retries. Storage capacity, financially backed uptime and staffed support are operator/service commitments. The screenshots also include third-party portfolio functionality; no blanket vendor-product parity is claimed.

Primary references: [Jira Premium](https://www.atlassian.com/software/jira/premium), [Program board](https://support.atlassian.com/jira-software-cloud/docs/what-is-the-program-board-in-my-plan/), [Release tracks](https://support.atlassian.com/organization-administration/docs/what-are-release-tracks/), [Kubernetes network policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), [RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/).

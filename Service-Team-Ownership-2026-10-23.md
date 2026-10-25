# Team-owned services — 2026-10-23

## Behavior and data preservation

Services use a required searchable **Owning team**, with no individual-person selector. New services have no person assigned implicitly. The field reuses `support_group_id` and validates the selected team against the current tenant and established eligible-team rules. Existing inactive assignments can remain during unrelated edits, while new inactive or approval-only team assignments are rejected. Service summaries show the owning team, CI count and criticality. Services without a team remain intact and show No owning team until assigned in the editor.

Migration `20261023_0143` makes `owner_id` nullable without dropping the foreign key or overwriting historical values. Existing individual references remain stored only for history and are unchanged on service edits. The schema change leaves CI mappings and change-impact behavior intact. Downgrade refuses before changing the schema if person-free services exist, rather than inventing people or discarding services.

## Verification

91 focused application, security, authorization, change-impact, REST, localization and migration-policy checks passed. Four migration checks passed on real isolated PostgreSQL and SQLite: tenant-name migration round trips plus the new team-ownership round trips, history preservation and guarded downgrade. Two real Chromium scenarios passed (desktop light and phone dark), covering creation with only an owning team and selected CI, editing, CI-role changes/removal, authenticated CHG submission, impact counters and accessibility. Ruff, compilation, whitespace, generated theme/source-catalog and Helm lint checks passed. The full application suite was not repeated for this bounded change.

## Acceptance

Accepted on MicroK8s **Helm 245**, application **1.113.67**, schema **20261023_0143**, private-registry digest `sha256:842a05983ebf1d076207f674f7e9a7df3c097dbbe6b3b2425cd90d3f252c212d`. 91 focused regression checks, 4 PostgreSQL/SQLite migration checks and 2 real-browser/accessibility scenarios passed. Backup `serviceops-20261023T141441Z.dump` was restore-tested (183 tables, 489 tickets, previous schema head). All four rollouts and retained Helm health test passed; health/readiness returned 200, public Access returned 302, storage identities were unchanged and recent logs had no error markers. Live rendering verified the team-only form and nullable legacy person column. The before/after assignment digest matched for both existing services. Six deployed runtime hashes matched local source. Source/wiki changes remain local and unpublished. [Acceptance evidence](Service-Team-Ownership-2026-10-23).

The retained Helm test started only after the upgrade command completed and release status was verified deployed, preserving the terminal release status. Live service-editor checks used existing records in an authorized application request context; no synthetic production services, CIs or changes were inserted. Deployment was through Helm with --wait and without --atomic. No database reset, production downgrade, GitHub publication, release or manual version edit occurred. Deployment values are maintained locally at `/Volumes/project/k8s/serviceops-values-microk8s.yaml`.

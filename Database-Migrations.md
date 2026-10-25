# ServiceOps database migrations

Current local acceptance head: **`20261017_0131`** (Helm 220, 2026-10-18). Four additive planning tables; PostgreSQL migration roundtrip and pre-upgrade backup restore passed. [Evidence](Project-Planning-2026-10-18).

Kubernetes production deployments run an explicit migration Job before application rollout; application startup verifies the expected schema. Revision
`20260726_0001` either creates a fresh schema or adopts a complete existing
ServiceOps schema without rewriting operational data.

The baseline downgrade deliberately fails because deleting an adopted database
is not a safe rollback. Later schema revisions must provide a reversible
one-revision downgrade and verification queries. Removing the baseline requires
restoring the validated pre-migration backup.

## Activity origin — 20261011_0118

This additive revision follows `20261009_0117` and adds nullable `source_platform` fields to comments and task history. Existing activity retains its original content and attribution. New authenticated mobile activity can carry `iOS`; browser headers do not set this field. Preservation, repeated upgrade and one-revision downgrade checks passed.

## Approval authority uniqueness — 20261011_0119

Follows `20261011_0118`. The unique key on approval-authority group links included the nullable team column, and PostgreSQL treats NULLs as distinct, so a tenant-wide authority (CCB, executive, record approval) could link the same group twice. The revision removes duplicates, keeping the oldest link, and adds a tenant-wide unique index. Approver lists never changed, because group members are resolved as a set.

## Public profile visibility — 20261011_0120

Follows `20261011_0119`. Adds per-field visibility for public profiles on user preferences. Mobile phone and employee ID default to private. PostgreSQL upgrade and rollback were verified.

## TOTP replay guard — 20261012_0121

Follows `20261011_0120`. Adds the nullable `user.mfa_last_totp_step` (bigint): the time step of the last accepted TOTP code, so the same code cannot sign in twice. Existing users start with no recorded step. Verified on PostgreSQL 17 from an empty database to head, then a one-revision downgrade and roll-forward with 20,098 seeded records: data preserved.

## Web Push subscriptions — 20261013_0122

Follows `20261012_0121`. Adds the `web_push_subscription` table (per-browser push endpoints, keys encrypted at rest, unique endpoint hash). Additive; the downgrade drops the new table.

## Search indexes for comments and numbers — 20261013_0123

Follows `20261013_0122`. PostgreSQL only: trigram (GIN) indexes on `comment.body`, `ticket.number` and `configuration_item.description`, so global search no longer reads every comment and ticket (20,000 tickets and 40,000 comments: ticket search query 86–310 ms → 1–2 ms). Other databases skip it. Downgrade drops the indexes; round trip verified.

## Asset tags unique per tenant — 20261013_0124

Follows `20261013_0123`. **Contract** revision (runs after 1.113.40): replaces the installation-wide `UNIQUE (asset_tag)` with a unique index on `(tenant_id, lower(asset_tag))`, so two tenants may use the same tag while a tenant still cannot repeat one in any letter case. Earlier application versions keep working (they check tags across all tenants before inserting). On SQLite the table is rebuilt. The downgrade restores the global constraint and fails, as it must, while two tenants share an identical tag. Verified on PostgreSQL and on SQLite with column- and table-level constraints.

## Project management — 20261014_0125

Follows `20261013_0124`. Additive: tables `project`, `project_member`, `project_status`, `work_item`, `work_item_assignee`, `work_item_watcher`, `work_item_label`, `work_item_comment`, `work_item_history` and `work_item_link`, plus the nullable `file_attachment.work_item_id`. Every table carries `tenant_id`; project keys are unique per tenant and work item numbers unique per project. The downgrade drops them, looking up constraint names so it works on a migrated database and on one built fresh by the baseline revision. Verified on PostgreSQL 17 from both.

## Project management phase 2 — 20261014_0126

Follows `20261014_0125`. Additive.

New tables:
- `work_item_resolution`, `work_item_link_type`;
- `project_component`, `project_version`;
- `work_item_component`, `work_item_fix_version`, `work_item_affects_version`;
- `work_item_worklog`, `work_item_vote`, `project_star`, `work_item_view`;
- `work_item_comment_reaction`, `work_item_key_alias`.

New columns:
- `project`: category, default assignee;
- `work_item`: remaining and spent time, environment, resolution, flag;
- `work_item_comment`: visibility.

Resolutions and link types are created with Jira's defaults the first time a tenant needs them. The downgrade drops the tables and columns, looking up constraint names. Verified on PostgreSQL 17 from a migrated and a freshly built schema.

## Approval policies — 20261014_0127

Follows `20261014_0126`. Additive: tables `approval_policy` (name unique per tenant and record kind, default and active flags) and `approval_policy_stage` (ordered stages; deleting a policy deletes its stages), plus the nullable `catalog_item.approval_policy_id` (set to null when its policy is deleted). Default policies are created by the application per tenant the first time they are needed, not by the migration. The downgrade drops the column, looking up its foreign key name, and both tables. Verified on PostgreSQL 17: downgrade to `20261014_0126` removed the tables, column and foreign key, and the upgrade from that schema recreated them.

## Dashboards — 20261016_0128

Follows `20261014_0127`. Additive: tables `dashboard` (personal, owned by a user, or shared by a support group; deleting the user or group deletes its dashboards), `dashboard_widget` (widget key, title, width, position and options; deleted with the dashboard) and `dashboard_home` (which dashboard opens first for a person). `user_workspace_layout` is unchanged: a person's first dashboard is made from it by the application. The downgrade drops the three tables. Verified on PostgreSQL 17: upgrade, downgrade to `20261014_0127` and upgrade again.

Current head: `20261016_0128`.

Take and restore-test a backup before deployment. Run the chart's migration job, then roll out matching application and worker images. Helm upgrades use `--wait` without `--atomic`, because committed migrations must not automatically roll back to an incompatible application image. Never manually stamp the schema version. [Deployment and recovery](Deployment-and-Recovery) records the acceptance process.

## Service offering names per tenant — 20261023_0142

Follows `20261021_0141`; contract revision after 1.113.67. Replaces installation-wide service-name uniqueness with `UNIQUE (tenant_id, name)` while retaining existing records. The web form also rejects case-insensitive duplicate names. PostgreSQL and SQLite upgrade/downgrade/upgrade checks cover existing records, duplicate rejection, shared names across tenants, and a downgrade refusal before schema changes when shared names exist. Administrators must resolve shared names before downgrading to global uniqueness.

## Team-owned services — 20261023_0143

Follows `20261023_0142`; contract revision after 1.113.67. Makes `service_offering.owner_id` nullable, preserving every existing person reference, team assignment and CI mapping. New service forms require an eligible owning team and do not accept individual ownership assignments. Existing unassigned teams are not fabricated or backfilled. PostgreSQL and SQLite tests cover upgrade, idempotence, legacy-reference preservation, person-free service insertion and guarded downgrade/re-upgrade. Downgrade refuses before schema changes while person-free services exist; it never invents a person to satisfy the older constraint.

## Hot-path foreign-key indexes — 20261025_0144

Follows `20261023_0143`. **Expand** revision. Adds btree indexes on `service_offering_ci.ci_id`, `task_ci.ci_id`, `requested_item.request_id`, `catalog_task.requested_item_id`, `ci_relationship.child_id`, `approval.enterprise_record_id` and `ticket.service_offering_id`, the foreign keys used by service impact, CI topology, request pages and search (PostgreSQL does not index foreign keys itself). The models declare the same indexes. Upgrade and downgrade skip indexes that already exist or are already gone. Verified on a disposable PostgreSQL 16: full upgrade from an empty database to head, model/schema comparison (types, nullability, foreign keys and unique constraints match; the only differences are the 23 intentional migration-only trigram and partial unique indexes), and a down/up/down/up round trip.

## Tenant on dependent records — 20261025_0145

Follows `20261025_0144`. **Expand** revision. Adds a nullable, indexed `tenant_id` (foreign key to `tenant`) to 22 tables that previously inherited their tenant only through a parent: operational tasks, task CIs/history/notes/SLAs, record links, ticket assignment groups, change ownership/revisions, checklists, major-incident and problem profiles, catalog task controls, schedule holidays, API rate-limit windows, and user preferences, favorites, recent views, external identities and role grants. Backfills each from its parent; the application fills new rows from the parent on every insert (`serviceops_core/dependent_tenancy.py`), including background jobs and API calls. `performance_sample`, `request_metric_total` and `route_rate_limit_window` are platform-wide and unchanged. Rehearsed in-cluster on a restored production copy and applied on MicroK8s: 3,798 rows backfilled, no cross-tenant mismatches; six rows (one operational task, one task CI, three history entries, one SLA) reference long-deleted tickets 3, 4, 8 and 9 and keep NULL. A later contract revision will make the column NOT NULL after those orphans are resolved. Downgrade drops the columns.

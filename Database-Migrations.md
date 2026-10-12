# ServiceOps database migrations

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

Current head: `20261012_0121`.

Take and restore-test a backup before deployment. Run the chart's migration job, then roll out matching application and worker images. Helm upgrades use `--wait` without `--atomic`, because committed migrations must not automatically roll back to an incompatible application image. Never manually stamp the schema version. [Deployment and recovery](Deployment-and-Recovery) records the acceptance process.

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

Take and restore-test a backup before deployment. Run the chart's migration job, then roll out matching application and worker images. Helm upgrades use `--wait` without `--atomic`, because committed migrations must not automatically roll back to an incompatible application image. Never manually stamp the schema version. [Deployment and recovery](Deployment-and-Recovery) records the acceptance process.

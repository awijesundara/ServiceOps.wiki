# Dashboard filter editor delivery — 2026-10-17

Dashboard links retain their applied ticket conditions and breadcrumb, with the filter editor closed. Choose **Filter** to edit. Run, Clear, Escape and outside click preserve the expected closed state.

**v1.113.50 released and deployed** (2026-10-17), signed source `1287a72`, governed release `8dacbcd`, GHCR image `ghcr.io/awijesundara/serviceops-server@sha256:eaf2eaacdbc4219f9dd11c3359e658f68342bfa977a7608f3159ad5823349760`, Helm **208**, unchanged schema `20261016_0128`. Browser regressions, hosted application/browser/security gates, all five RPM build/install/checksum/provenance checks, and live health/readiness/Helm/source/storage/public-access/log checks passed. All 487 tickets and 1,068 users remain present. Backup `serviceops-filter-release-backup-20261017` was restore-tested.

Validation: two local Chromium journeys (desktop and phone), 11 dashboard tests, JavaScript syntax, Ruff and diff checks. [Source gate](https://github.com/awijesundara/ServiceOps/actions/runs/38978352688), [CodeQL](https://github.com/awijesundara/ServiceOps/actions/runs/38978352683) and [governed release](https://github.com/awijesundara/ServiceOps/actions/runs/38979102605) passed. The stable release includes five RPMs and five checksums; signatures, SBOM and provenance were independently verified.

MicroK8s web, outbox, events and AI workers are ready. Health/readiness, retained Helm test, deployed filter script hash, all ServiceOps PVC identities, 160 public database tables, 487 tickets and 1,068 users pass. The public API answers 200 and the website retains its Cloudflare Access redirect (302). Recent pod logs have no ERROR/CRITICAL records or tracebacks. Backup `/backups/serviceops-20261016T225325Z.dump` restored successfully into an isolated scratch database, then the scratch database was removed.

Helm revision 207 was cancelled after a preparation command used system Python without PyYAML. The values were corrected using the project environment, and the deployment rolled forward to successful revision 208 without an automatic rollback. No new schema migration was introduced.

Browser interaction was verified against the disposable local application; no authenticated production-browser or physical-iOS session is claimed. The previous local candidate was replaced with the governed GHCR release image. Unrelated infrastructure capacity and Cloudflare working-tree edits are preserved.

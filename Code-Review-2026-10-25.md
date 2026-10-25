# Security, performance and maintenance review — 2026-10-25

This review preserves the existing uncommitted service/UI work and application version 1.113.67. No commits, tags, hosted workflows or external publication were performed. Local acceptance completed through the existing MicroK8s Helm deployment at **revision 258**.

## Technical Design Analysis

Keep existing authorization, tenant resolution, CSRF, provider routing and transactional service-editing boundaries. Reject malformed inputs before comparison, count provider usage exactly in PostgreSQL, and replace repeated relationship reads with a batch query. Provider usage results contain one immutable aggregate per connection; minute counts, token sums, earliest minute call and provider-local daily counts retain their separate meanings. Calendar-day reset calculations must preserve daylight-saving transitions. Database errors continue to propagate to the existing request/worker error boundaries instead of returning fabricated usage.

## Confirmed findings and corrections

| Finding | Correction and evidence |
|---|---|
| P2: Provider allowance accounting silently truncated tenant history at 20,000 rows. A 20,001-call reproduction incorrectly left a spent provider available. | Two database queries return exact usage aggregates, one row per connection. No call-history materialization or global row cap. SQLite regression covers 20,001 calls; separate cases cover tenant isolation, multiple provider timezones, exact minute boundary and real PostgreSQL execution. |
| P2: Non-ASCII CSRF input raised `TypeError` and returned 500. | Reject non-ASCII tokens with 400 before constant-time comparison. Form and header cases reproduce the old defect. |
| P2: Non-ASCII metrics bearer input reaches the same unsupported string-comparison path. | Compare UTF-8 bytes in constant time. Invalid tokens return 401; the valid token still permits scraping. |
| P2: Daily provider reset waits assumed 24 hours. | Calculate the next local calendar midnight before converting to UTC. Regressions cover 23-hour and 25-hour Los Angeles days. |
| P3: Service CI mapping saves queried existing links once per selected CI. | One tenant-scoped batch lookup preserves mappings and duplicate handling. A 12-CI request now performs one mapping SELECT. |
| P3: Pinned setuptools 84.0.0 is covered by GHSA-xmj3-9gf7-h52w. | Pin 84.1.0; refreshed application-requirements audit reports no known vulnerabilities. This advisory concerns Windows legacy wheel installation; production Linux images remove setuptools after build. [Publisher advisory](https://github.com/pypa/setuptools/security/advisories/GHSA-xmj3-9gf7-h52w). |
| Test maintenance: deployment-policy regressions tried to copy mounted-volume filesystem flags onto macOS temporary files. | Copy content only. Preserve assertions that automatic rollback across committed migration hooks is rejected. |

## Security evidence and remaining exposure

The pinned Python application dependency audit reports zero known vulnerabilities at scan time. This is separate from image and source analysis and is not proof of absence of vulnerabilities.

The full image scan reports **44 HIGH, 72 MEDIUM, 96 LOW and 1 UNKNOWN package findings**, with **no fixes listed** in the scanner's current Debian advisory data. The 44 HIGH entries correspond to eight distinct advisories, repeated across packages sharing a source. They remain recorded in [image findings](docs/evidence/20261025-code-review/image-vulnerabilities.json), including advisories for util-linux mount/nsenter behavior, libacl pathname handling, ncurses infocmp, systemd-homed and Perl Archive::Tar. `systemd-homed` and `Archive/Tar.pm` are absent from the candidate image; `infocmp` is installed. Absence of an affected component narrows applicability but does not erase scanner findings. The container runs as a non-root user with all capabilities dropped, privilege escalation disabled, a read-only root filesystem and RuntimeDefault seccomp. Privileged local mount/ACL prerequisites are not granted to application requests. No claim is made that these OS advisories are patched or that every possible exploit chain has been excluded. Re-scan when Debian publishes fixes.

Bandit reports **4 HIGH, 24 MEDIUM and 33 LOW warnings**. The four HIGH warnings concern offline localization tools that call Jinja `Environment.parse()` to inspect syntax; they do not render untrusted HTML. Medium warnings were inspected: escaped Markup composition, administrator-selected installer URLs, container heartbeat paths, listener bindings and trusted database identifier enumeration. The report is retained without suppressing warnings or equating analyzer severity with a demonstrated exploit. [Static results](docs/evidence/20261025-code-review/static-analysis.json).

Review scope included authentication/session/CSRF hooks, bearer-token boundaries, existing tenant/permission regression coverage, attachment and outbound-request controls, provider accounting, service saves, migration/deployment policy and the current working-tree changes. It is a bounded source review supported by automated tests, not a proof of every route, dependency, concurrency interleaving or third-party deployment.

## Validation and delivery

Focused application/routing/service regressions: 102 passed before the final malformed-token additions. Final focused security, performance, resilience and browser checks: **31 passed**. Separate real PostgreSQL quota and transaction checks: **10 passed**. Desktop light and phone dark service-editor browser journeys include CSRF, saved-state behavior, CI preservation and axe accessibility checks. The first sandboxed run was superseded because local sockets were blocked. A later run passed 2,277 tests but exposed three mounted-file metadata setup failures; those tests were repaired without relaxing their policy assertions. The final complete suite passed: **2,290 passed, 242 skipped**, with no failures. Opt-in PostgreSQL and browser checks were run separately as described above. Lint, compilation, version consistency, migration policy, single Alembic head, Helm lint, supply-chain policy and wiki links passed. [Complete suite](docs/evidence/20261025-code-review/complete-tests.log).

Fresh PostgreSQL backup `/backups/serviceops-review-20261024T172227Z.dump` restored successfully into a disposable database: 183 public tables, 490 tickets, 1,068 users and Alembic head `20261023_0143`. The initial verification query used an incorrect user-table name; the corrected backup/restore job passed and removed its scratch database. No production schema or operational records were changed by the review.

Authenticated live external SSO, external AI-provider acceptance, recovery from loss of both cluster nodes, and a new sustained capacity/load rehearsal are not established by these checks. No new capacity or zero-vulnerability claim is made.

## Completed local acceptance

Helm **258** is deployed with temporary local candidate `localhost:32000/serviceops@sha256:373064726cfcd6f40121220d0beed04aebae01fd68e28175235152cb74a1a32a`. All four application deployments are ready. **726 runtime source files** match the workspace, schema remains `20261023_0143`, and 490 tickets / 1,068 users and all six bound PVC identities are retained. Health, readiness, liveness and the retained Helm test pass. The website and metrics remain behind Cloudflare Access (302); public OpenAPI returns 200 and an unauthenticated API request returns 401. Complete logs from the five new application containers contain no ERROR/CRITICAL entries or tracebacks. [Acceptance evidence](docs/evidence/20261025-code-review/acceptance.json) · [Source manifest](docs/evidence/20261025-code-review/source.json) · [Live checks](docs/evidence/20261025-code-review/live.log) · [Helm test](docs/evidence/20261025-code-review/helm-test.log).

The older `/Users/anushka/Github/k8s` path is absent in this environment; the maintained values file is `/Volumes/project/k8s/serviceops-values-microk8s.yaml`. The candidate is for local acceptance and does not replace governed release publication. Docker's export omitted build-attestation data, so containerd produced a platform-filtered registry index referencing the same scanned AMD64 runtime layers. No signed-release or provenance claim is made for this local candidate.

An existing startup warning remains: `API_TOKEN_PEPPER` falls back to `SECRET_KEY`. Current tokens continue to work, but application-secret rotation would invalidate them unless the existing derivation key is preserved as a dedicated pepper first. This review does not rotate or copy production credentials. It is an operational key-lifecycle limitation, separate from the malformed-input defects corrected here.

The temporary PostgreSQL test container was removed. The unsuccessful first backup-verification job was superseded by the successful fresh restore check; backup dump files and the successful job evidence are preserved.

[Dependency audit](docs/evidence/20261025-code-review/dependency-audit.json) · [Quota reproduction](docs/evidence/20261025-code-review/reproduction.log) · [CSRF reproduction](docs/evidence/20261025-code-review/csrf-reproduction.log) · [PostgreSQL checks](docs/evidence/20261025-code-review/postgres.log) · [Final focused checks](docs/evidence/20261025-code-review/final-focused.log) · [Backup verification](docs/evidence/20261025-code-review/backup-final.log).

## Governed publication follow-up

The accepted candidate is superseded by signed **v1.114.0**, deployed on MicroK8s **Helm 259**. Hosted validation, release artifacts, provenance/source distinctions, live acceptance and the two subsequently approved CodeQL false-positive dismissals are recorded in the [release evidence](Release-v1.114.0-2026-10-25).

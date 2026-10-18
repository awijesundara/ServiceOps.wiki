# Architecture and adversarial correctness review — 2026-10-17

## Assessment

Keep the modular monolith and PostgreSQL. ServiceOps already has useful bounded modules, tenant-aware queries, declarative lifecycle tables, audit history, an outbox, pinned delivery artifacts and substantial regression coverage. The next investment should strengthen shared correctness rules across those modules: one acting identity, one authorization decision, and an explicit transaction boundary for every business command.

The most serious failures in this review occurred between individually reasonable operations: an ORM object read before a lock, an authentication code checked before a competing commit, or a notification exception caught after PostgreSQL had already aborted the transaction. Increasing service count or adding caches would increase the number of such boundaries. Move commands incrementally into bounded services while retaining the existing interfaces and behavior.

This was a whole-repository automated review with manual inspection concentrated on authentication, role and tenant boundaries, API input handling, approval/task lifecycles, project operations, caches, event delivery, rendering and deployment. It is not a claim that every execution path or every possible interleaving has been proven correct.

## Confirmed defects and completed fixes

| ID | Priority | Reproduction / effect | Fix and regression evidence |
|---|---|---|---|
| AR-01 | P1 | A PostgreSQL error inside best-effort `pg_notify` was caught, but left the transaction aborted; COMMIT could silently lose the business write. A real division-by-zero injection reproduced a missing notification row. | Real-time SQL is isolated in a savepoint. The same injected failure now preserves the committed row and logs the failure. Actual LISTEN/NOTIFY, SSE and outbox-wakeup tests also pass. |
| AR-02 | P1 | Two requests holding the same MFA backup-code list both consumed one single-use code successfully. | Compare-and-swap consumption of the stored list, with bounded retries and a diagnostic on contention. PostgreSQL stale-read regression verifies only one success. |
| AR-03 | P1 | Parallel mobile refresh requests both redeemed the same refresh token, returning two successful rotations. | Lock and refresh the active token row before rotation; the second request no longer finds the consumed token and answers 401. Tested through concurrent HTTP requests. |
| AR-04 | P1 | Concurrent password-recovery submissions both reset the password using one link. | Lock the unused recovery row on POST and check account/tenant usability. Concurrent form regression now yields one redirect and one invalid-link response. |
| AR-05 | P1 | Preloaded concurrent votes could leave an all-approvers chain Running after all votes were Approved, or accept another vote after rejection. | Serialize on the approval chain and refresh lifecycle fields before deciding, preserving pending delegation fields and a consistent lock order. Both PostgreSQL interleavings now pass. |
| AR-06 | P1 | Quoted JSON/dictionary secret keys escaped redaction. Environment-style keys, escaped quoted values, quoted Authorization headers and credential URLs also needed coverage. | Redaction handles those structures, Bearer/Basic headers, session and MFA fields, prefixed secret names and URL userinfo. Formatted logging tests verify that secret values disappear while safe context remains. |
| AR-07 | P1 | Hard-coded admin equality disagreed with the role hierarchy and selected acting role. Superadmins lost expected domain privileges and could miss mandatory-admin MFA; requester demotion retained admin authority. | Shared identity-role lookup, hierarchy-aware checks, effective-role API projections/actions, and staff-only fulfillment authority. Eighteen negative/positive matrix cases failed on the original release and pass after the fixes, including a missing tenant check when adding request items. |
| AR-08 | P1 | Project-role caching survived full/savepoint rollback, bulk membership changes and unflushed actor deactivation. | Project roles use the request-environ cache and shared model-write/rollback invalidation; the cache key includes actor activity and tenant identity. All four previously failing permission regressions pass. |
| AR-09 | P2 | A project loaded before another request committed reused a stale `next_number`, despite taking a row lock, and hit the work-item uniqueness constraint. | Refresh the locked project row for creation and cross-project moves. A deterministic two-connection PostgreSQL regression allocates numbers 1 and 2. |
| AR-10 | P2 | Concurrent one-hour work logs recorded 120 minutes spent but reduced a ten-hour remaining estimate to nine hours rather than eight. | Serialize time-log mutations on the parent work item and refresh the current counters. The PostgreSQL regression now preserves both reductions; edit/delete use the same lock. |
| AR-11 | P1/P2 | An epic could move while its children remained in a private source project; a parent with subtasks could become an epic; moved Done statuses did not maintain resolution fields. | Reject moves/conversions that violate the hierarchy and apply the existing resolution rules to moved work items. Three previously failing integrity regressions now pass. Production aggregate checks found no existing cross-project parent rows. |
| AR-12 | P2 | Wrong JSON types produced 500s or were silently coerced: numeric text, object labels, Boolean/fractional IDs, infinity, non-object drag/preview bodies. | Validate types and whole-number ranges at shared boundaries; malformed requests answer 400 and leave no work item behind. Nineteen previously failing cases now pass. |
| AR-13 | P3 | IMAP/LDAP cleanup and an unavailable AI draft reference could fail without a diagnostic. | Keep graceful cleanup/fallback behavior and add sanitized warning messages. No provider payload, credentials or draft text is logged. |

## Technical design decisions

- Enforce single use inside the transaction, not by a preceding read alone. A token or code becomes consumed only when the successful transaction commits.
- Refresh ORM state after acquiring the lock. Identity-map objects can otherwise preserve values read before another transaction committed.
- Keep authorization caches strictly request-scoped and invalidate them on ORM writes, bulk writes, rollback, role changes and actor-state changes.
- Distinguish account-wide policy from acting-role permissions. Mandatory administrative MFA follows the highest account role; request authorization follows the selected role.
- Isolate optional PostgreSQL work in a savepoint. Logging an SQL failure does not restore an aborted PostgreSQL transaction.
- Use existing lifecycle and resolution services for every entry point. API, board and cross-project operations must preserve the same rules.
- Keep automatic repair conservative. No data was rewritten to make tests pass, no deployed migration was changed, and no new migration is required.

## Verification

- Baseline before fixes: **1,916 passed, 153 skipped**; the existing seeded malformed-input sweep found zero failing routes. The adversarial regressions exposed defects outside that coverage.
- Final functional suite: **1,994 passed, 161 skipped**. Relevant optional browser/PostgreSQL tests were also executed separately; the skip count is not presented as full integration coverage.
- New architecture cases: **86 regressions**, plus three request-performance checks (**89 passed** in the final focused run). Includes eight real PostgreSQL concurrency/failure cases. The final sanitized AI diagnostic also passed **155 AI routing/privacy tests**.
- Chromium desktop/mobile, light/dark and accessibility journeys: **9 passed** across projects, administration assignments and dashboard filtering.
- Real PostgreSQL LISTEN/NOTIFY, event service and outbox wakeup suite: **9 passed**.
- Complete final seeded page/form/API malformed-input sweep: **zero distinct failing routes**.
- Dependency vulnerability audit: **zero known vulnerabilities** in pinned application dependencies at review time.
- Static security findings were manually triaged: **24 warnings (16 MEDIUM, 8 LOW), zero HIGH**; remaining warnings concern escaped Markup construction, administrator-configured http(s) installer probes, non-security random selection, and configuration-key labels. They are not represented as zero analyzer warnings.
- Ruff, Python compilation, JavaScript/shell syntax, generated localization source, version consistency, single Alembic head, Compose configuration and Helm lint pass.
- A mandatory PostgreSQL transaction/real-time step was added to the source supply-chain workflow. Its YAML and shell syntax pass locally and the test bodies pass locally. No hosted pipeline was run or published for this review request.

## Acceptance deployment

Verified local candidate **`cand-architecture-20261017`**, based on **v1.113.50** (`8dacbcd`), MicroK8s Helm **210**, image `localhost:32000/serviceops-server@sha256:20a0f15fe390e9fb5640c92020d83829df53641125d35cff98c92699e179c8ec`. Schema remains `20261016_0128`; all 487 tickets, 1,068 users and database/uploads PVC identities are preserved. This review is implemented and deployed for local acceptance, with no commit, push, version edit or hosted pipeline execution.

Validation: **1,994 passed, 161 skipped** in the full functional suite; **89 focused checks** (86 new regression cases, including eight real PostgreSQL cases, plus three query-budget checks); **9 Chromium/browser/accessibility** and **9 PostgreSQL real-time** checks; **155 final AI routing/privacy** checks after the diagnostic follow-up. Seeded malformed-input sweep: zero failing routes. Dependency audit: zero known vulnerabilities. Source/configuration/version/localization/Helm gates pass. Hosted execution of the new mandatory PostgreSQL CI step remains unverified until an authorized push.

All 18 reviewed runtime/deployment-definition file hashes match the running image. Web, outbox, events and AI workers are ready; health/readiness and the retained Helm test pass. The public API answers 200, the website retains Cloudflare Access (302), and recent logs contain no ERROR/CRITICAL records or tracebacks. Backup `serviceops-arch-final-backup-20261017` produced `/backups/serviceops-20261017T023205Z.dump` and restored 160 tables and 487 tickets successfully into a scratch database, then removed it.

The first accepted review candidate was Helm 209; final diagnostic/CI-definition completion rolled forward to Helm 210 after a fresh backup/restore check. No schema or data rollback was needed.

Production read-only aggregate checks found zero cross-project parent links, zero project counters behind item numbers and zero completed-vote chains stuck on Requested gates. No record repair was needed.

[Machine-readable evidence](docs/evidence/architecture-review-2026-10-17.json).

## Coverage limits and architectural priorities

Live external LDAP/Keycloak/SMTP/Teams/APNs and a real external AI provider were not revalidated; local contract/fault tests do not establish those service credentials or availability. No authenticated production-browser or physical-iOS run, new 500-user capacity result, independent penetration test or formal compliance certification is claimed.

Next architectural slices, proposed rather than disguised as completed work:

1. Maintain a command-invariant matrix: tenant and actor, allowed lifecycle, required fields, lock order, retry/idempotency behavior, durable side effects and expected failure response. Run the same cases through web and API entry points.
2. Gradually extract business writes from route modules and `app.py` into bounded command services. Preserve the working interfaces; make authorization and lifecycle rules single-source before increasing architectural distribution.
3. Expand PostgreSQL fault/interleaving coverage for cancellation, reapproval, outbox retries and recovery. Treat external delivery as at-least-once and use destination idempotency where available; do not promise exactly-once network delivery.
4. Measure availability and p95/error budgets on the actual chosen footprint. The existing single-replica deployment is preserved; no new capacity or high-availability claim is inferred from passing tests.

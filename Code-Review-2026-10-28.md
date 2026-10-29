# ServiceOps review and fixes — 2026-10-28

## Confirmed findings

| Priority | Trigger and failure | Correction |
| --- | --- | --- |
| P2 | A mobile Keycloak handoff redeemed after the account becomes locked still issued mobile access/refresh tokens. | Recheck account lockout at redemption, audit the refusal, commit consumption of the single-use code, and return 423 without creating a client session. |
| P2 | Malformed IPv6 or Unicode authorities in a Referer header raised ValueError after an acting-role save. | Shared redirect helper catches URL parsing failures and redirects to the application-built fallback. |
| P2 | Truthy arrays, strings, numbers or booleans posted to either push-subscription route raised AttributeError instead of rejecting input. | Require a JSON object before reading subscription fields; return 400 for other payload types. |

All findings were reproduced through application routes before correction: four initial authentication/redirect regressions failed and eight push-payload regressions failed. These are malformed-input and account-state defects; no broader exploitation or absence-of-vulnerabilities claim is made.

## Design

Retain the existing PKCE handoff, expiry, account/tenant activation and single-use semantics. Reuse the shared account_locked predicate immediately before session issuance; consume refused handoffs durably so unlocking an account cannot revive a refused code. Keep redirect destinations inside the app and preserve valid same-origin navigation. Validate JSON shape at route boundaries before database writes. No migration, version change, account provisioning, role changes or secret rotation is required.

## Validation

The final focused authentication, redirect and Web Push suite passes: **58 passed**. Separate real PostgreSQL transaction/security checks pass: **10 passed**. Three real Chromium desktop light/dark and phone accessibility/control checks pass. Lint, Python compilation, migration-safety policy, Helm lint, supply-chain policy and diff whitespace checks pass. The isolated pip-audit scan of pinned Python application requirements reports no known vulnerabilities at scan time ([audit](docs/evidence/20261028-review/dependency-audit.json)); this does not cover OS packages or prove the absence of vulnerabilities.

A fresh backup restored into an isolated database: `/backups/serviceops-review-20261028T2000.dump`, schema `20261027_0146`, **183 public tables and 491 tickets**. The first backup job used the chart interface rather than the live CronJob interface and failed before creating a backup; the corrected job uses the existing PG environment and passed, then removed its scratch database.

The initial restricted broad test invocation was superseded because local HTTP listeners were blocked by the sandbox. The final complete application suite passed: **2,349 passed, 246 skipped**, with 46 warnings in 720.70 seconds ([full results](docs/evidence/20261028-review/full-tests.log)). The skips are opt-in checks; separately executed PostgreSQL and browser checks are reported above. Local acceptance passed as recorded below.

## Scope and limitations

Bounded source review covers shared redirect handling, web/mobile account-state checks, tenant/account boundaries, subscription input validation, outbound endpoint guards and existing security/transaction regressions. Browser tests use disposable records, not production records. External Keycloak/LDAP/Cloudflare authenticated-provider completion, external Web Push receipt and sustained capacity testing are not established by these checks. Existing dependency and operating-system exposure is not inferred to be cleared. No GitHub workflow, commit, push, tag or publication is requested or performed. The existing presentation working-tree change is preserved.

[Focused tests](docs/evidence/20261028-review/focused-tests.log) · [PostgreSQL checks](docs/evidence/20261028-review/postgres-tests.log) · [Browser checks](docs/evidence/20261028-review/browser-tests.log) · [Source manifest](docs/evidence/20261028-review/source.json).

## Completed local acceptance

Helm **270** runs temporary candidate `localhost:32000/serviceops-server@sha256:0b5b0a210cc750158509ad7abec22010f093fde39ff6fd9a956dd979247484ac`, built from the current v1.114.5 working tree (baseline commit `66af067`) with these fixes. Version files are unchanged. This is local acceptance, not a governed release or hosted-CI result.

All four application deployments are ready; the retained Helm test passed. `/health`, `/ready` and `/live` return **200**, including migration, audit encryption, database, uploads and worker readiness checks. The three changed runtime source hashes match the workspace. Schema remains `20261027_0146`, with **491 tickets** retained; all six namespace PVC identities and bound volume names match the pre-upgrade snapshot. Complete startup logs from the five new deployment containers have no ERROR/CRITICAL, traceback or HTTP 5xx markers. Startup probes briefly refused connections while containers initialized; all settled ready with zero restarts.

Public site and metrics return Cloudflare Access **302**; public OpenAPI returns **200**, and unauthenticated ticket API access returns **401**. The environment values working tree now tracks the candidate digest and verified backup reference. The external backup CronJob remains in place; the chart's own optional backup CronJob is disabled, as before. No operational records or credentials were changed for testing.

[Acceptance](docs/evidence/20261028-review/acceptance.json) · [Runtime checks](docs/evidence/20261028-review/runtime.log) · [Helm test](docs/evidence/20261028-review/helm-test.log) · [Backup restore](docs/evidence/20261028-review/backup-restore.log) · [Deployment](docs/evidence/20261028-review/deployment.log).

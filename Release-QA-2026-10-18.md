# Application review and release QA — 2026-10-18

## Scope and design

Reconciled the local UI work with upstream v1.113.51, preserving its liveness/allowlist and PostgreSQL-startup fixes. Reviewed project input validation, tenant/permission boundaries, transaction handling, frontend navigation, deployment recovery and release gates. No schema or version files were changed manually.

## Confirmed findings and fixes

- **Deployment recovery:** ServiceOps upgrades in the hosted workflow, installer and update helper used automatic application rollback after committed migration hooks. They now wait without automatic rollback; recovery guidance requires a compatible roll-forward image or a separately restored and validated database. The supply-chain gate rejects regression in all three paths. Independent policy-controller upgrades retain their existing behavior.
- **Numeric validation:** oversized team capacities raised an overflow; fractional identifiers could be truncated and infinite identifiers raised an exception. Strict types, finite/range checks and overflow handling now produce controlled client errors. Intake regression verifies no work item or form response is left behind on an invalid submission.
- **Selected-tab visibility:** a later project tab could be highlighted outside the visible strip after reload. The strip now reveals its current section on load and resize without moving focus or scrolling the page.
- **Continuous QA coverage:** hosted CI now runs all project browser regressions, shared-control and list-filter checks, and the PostgreSQL hierarchy/planning/premium tests.

The release also includes the previously accepted shared control sizing, focused project menu, active-section indicators and responsive layout fixes. [Control standards](Interface-Control-Standards).

## Verification

Local QA passed: **2153 application tests**, **44 real browser/accessibility checks**, **31 PostgreSQL checks** and **28 final deployment/validation checks**. The default suite skips 210 opt-in/infrastructure cases; relevant browser and PostgreSQL gates ran separately. Lint, compilation, version consistency, single migration head, migration policy, shell/JavaScript checks, Compose rendering, chart validation and supply-chain policy passed. Hosted release and MicroK8s acceptance remain in progress. Regression reproduction and isolated QA artifacts are kept outside the application repository. No production credentials or data were used for browser fixtures.

## Limits

Passing these gates is not a claim of zero defects or complete Jira/JSM parity. Authenticated external identity-provider and live third-party AI acceptance are not re-exercised by this review; their synthetic regression coverage remains in the application suite. Live rollout checks verify readiness, workers, migration head, immutable source/image identity, database/storage preservation, public Access and logs.

[Application suite](docs/evidence/release-qa-20261018/application-tests.txt) · [Browser/accessibility](docs/evidence/release-qa-20261018/browser-tests.txt) · [PostgreSQL](docs/evidence/release-qa-20261018/postgres-tests.txt) · [Deployment safety](docs/evidence/release-qa-20261018/deployment-tests.txt).

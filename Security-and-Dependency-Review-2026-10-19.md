# Security and dependency review — 2026-10-19

Reviewed GitHub CodeQL, Dependabot and secret-scanning alert lists: no open alerts at review time. Recent CodeQL logging findings are marked fixed, not dismissed. The closed security PR branch retains unmerged historical changes and is preserved.

## Dependency fixes

Reviewed and combined PRs #3–#8 in signed commit `e7cf8841b09740f78d18226647291d75c19a198f`: dnspython 2.9.0 limits malicious DNS decompression chains; boto3 1.43.112 and ruff 0.17.0; refreshed digest-pinned Python 3.14 base; updated SHA-pinned CodeQL and artifact actions. Publisher release references and container manifest were checked. No schema changes or hand-edited application versions.

**Local validation:** 2157 application tests passed, 213 opt-in checks skipped; lint and supply-chain policy passed. Hosted browser/build/security gates and governed v1.113.54 publication passed for this batch. This dependency run also passed 31 real PostgreSQL checks. Of 47 local browser checks, 44 passed in the parallel run and the three timeouts passed individually; the hosted browser gate passed. Earlier disposable application acceptance passed 100 smoke checks (6 optional rack-fixture skips).

Owner approved cleanup. All seven dependency PRs (#3–#9) are closed after their exact changes were incorporated into main. The eight explicitly approved obsolete branches were deleted after verifying their exact tips. Main, the unmerged security branch and the newer dependency branch are preserved. The prior ruleset was absent at cleanup start; its original protections were restored before deletion. Only the deletion rule had a temporary exception for the eight approved names. Full deletion, force-push, signed-commit and code-review rules are restored; the temporary ruleset is removed. [Cleanup evidence](docs/evidence/security-review-20261019/branch-cleanup.json).

[Application commit](https://github.com/awijesundara/ServiceOps/commit/e7cf8841b09740f78d18226647291d75c19a198f) · [Hosted source gate](https://github.com/awijesundara/ServiceOps/actions/runs/39169757564) · [Earlier review](Release-QA-2026-10-18).

Premium sandboxes remain disabled because the legacy cluster CA fails strict X.509 checks. This review does not weaken TLS or change cluster authorization. Live external SSO and third-party AI acceptance are not repeated by the dependency suite.

## Follow-up dependency PR #9

Dependabot opened PR #9 during the review. Reviewed its publisher notes and tested Authlib 1.9.1, boto3 1.43.114, ruff 0.17.1 and Playwright 1.64.0. Authlib includes stricter JWT/OAuth validation. The full application suite (2157 passed, 213 opt-in skips), lint, dependency consistency and 31 real PostgreSQL checks passed. All 47 serial browser/accessibility checks passed. Follow-up signed commit `ceb4032adb2be736c017985a77806bb32e598e4b` is pushed; hosted security/build/browser gates and governed v1.113.55 release passed.

## v1.113.55 acceptance (superseded)

**v1.113.55** is deployed by immutable GHCR digest on **Helm 230**. Tag/commit/image signatures, image provenance/SBOM and all five RPM checksums/provenance verified. All five RPM distributions passed hosted installation tests.

All four enabled workloads are ready. **687 deployed runtime files** match the signed source. Schema `20261018_0133`, 181 tables, 487 tickets, 4 projects, 50 work items and 1068 users are preserved, as are database/uploads PVC identities. Fresh backup restored successfully into an isolated database. `/health`, `/live`, `/ready`, retained Helm test, public API, website Access and complete new-pod logs passed. The acceptance helper initially referenced an obsolete liveness URL; it was corrected to the implemented `/live` route and the complete acceptance run passed.

[v1.113.55 verification](docs/evidence/security-review-20261019/v1.113.55-verified-release.json) · [Local QA summary](docs/evidence/security-review-20261019/local-qa-summary.json) · [v1.113.55 acceptance](docs/evidence/security-review-20261019/v1.113.55-acceptance.json) · [Signed source](https://github.com/awijesundara/ServiceOps/commit/397abc780edd25800272d8751f9f393e63d833b8).

## New upstream changes reviewed during acceptance

New signed commits reached main after v1.113.55 acceptance. Reviewed malformed Markdown placeholder/URL handling, private-only token-less metrics, unused-code removal, mobile dashboard/list permission boundaries and repaired portable browser checks. The older migration change only edits its description; no schema transition is added. **2161 application tests**, **31 PostgreSQL checks**, **35 focused admin/AI/theme checks** and **2 additional admin browser checks** passed (213 infrastructure/opt-in skips in the default suite). Hosted image/browser/security gates and all five RPM installation tests passed; v1.113.56 publication and live acceptance completed. [Mobile dashboard usage](App-Guide#mobile-dashboards-and-ticket-drill-down).

## Final acceptance — v1.113.56

New upstream work is included in **v1.113.56**, accepted on **MicroK8s Helm 231**. Another session performed this rollout; this review independently verified the result instead of starting a competing upgrade. All **686 runtime files** match the signed release, all four enabled workloads are ready, schema/data/PVCs are preserved, the newly retained Helm test passed, and public API/Cloudflare behavior and new-pod logs passed. Proxied metrics without credentials return **404**.

A fresh backup, `serviceops-20261018T233642Z.dump`, was separately restore-tested before rollout. The deployed Helm recovery reference is recorded separately in the policy evidence. Premium sandboxes remain disabled with strict TLS preserved. Existing startup warnings note that API token pepper falls back to the application secret; secret rotation must preserve token compatibility. Authenticated live SSO/AI and installed iOS client rendering are not claimed by this acceptance.

[Signed release verification](docs/evidence/security-review-20261019/verified-release.json) · [Final live acceptance](docs/evidence/security-review-20261019/acceptance.json) · [QA scopes and results](docs/evidence/security-review-20261019/local-qa-summary.json) · [Deployed policy](docs/evidence/security-review-20261019/deployed-policy.json) · [Metrics check](docs/evidence/security-review-20261019/metrics-acceptance.json) · [v1.113.56 release](https://github.com/awijesundara/ServiceOps/releases/tag/v1.113.56).

Release retention is complete: only v1.113.56 remains among GitHub releases and remote tags. GHCR package versions were preserved. [Retention evidence](docs/evidence/security-review-20261019/retention.json).

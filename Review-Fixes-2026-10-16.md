# Review fixes — 2026-10-16

**v1.113.49 is released and deployed on MicroK8s (Helm 205).** B-465 fixes the five defects found in the v1.113.48 review and the owner's earlier permission-cache work.

| Finding | Fixed behavior | Regression coverage |
|---|---|---|
| P1: restricted comments leaked through the work-item API | API uses the same comment-visibility policy as the web interface | Administrator, member, viewer and reader projections |
| P2: permission cache survived rollback | Transaction-dependent caches clear on full and savepoint rollback | Rolled-back grants and group memberships |
| P2: sole project administrator could be demoted | Membership updates/removals serialize on the project and preserve an administrator | Refused final-admin demotion; allowed demotion after promoting another administrator |
| P2: creation discarded remaining estimate | Creation passes the explicit remaining estimate to the validated service | Zero, nonzero, omitted and invalid inputs; idempotent API replay |
| P2: moved keys failed through the API | Shared lookup resolves aliases and checks destination access | Reads, updates and comments through old keys; refusal after membership removal |

The previous performance work is preserved: comment/attachment preloading, permission caches and worker recycle settings. Notification polling keeps the newer ETag behavior and the two-query notification budget. Unrelated infrastructure capacity and Cloudflare edits remain local.

## Validation

- **1,916 tests passed, 151 skipped** (environment/opt-in checks); nine warnings.
- **5** desktop/mobile Chromium journeys and axe-core accessibility checks passed.
- **25** regressions passed again from the mounted checkout; **28** with request-performance checks in the isolated copy.
- Lint, whitespace, shell syntax, generated stylesheet, version consistency, Helm lint and built-image startup passed.
- [Source quality gate](https://github.com/awijesundara/ServiceOps/actions/runs/38901965680), [CodeQL](https://github.com/awijesundara/ServiceOps/actions/runs/38901965635), and [governed release](https://github.com/awijesundara/ServiceOps/actions/runs/38902936532) completed successfully. The release includes clean RPM build/install tests for EL8, EL9, EL10, Fedora 43 and Fedora 44.
- Independent Cosign image signature, GitHub provenance, CycloneDX SBOM attestation, and all five RPM checksum/provenance checks passed.

## Published and running

- [Stable v1.113.49 release](https://github.com/awijesundara/ServiceOps/releases/tag/v1.113.49): five RPM packages and five checksums.
- Signed source commit `abce4b57dc3b4f2fe591475eddf92ff9b6c42dff`; verified governed commit `01db050896136bb24a6ff07cf545d9defa390a87` and tag.
- GHCR image `ghcr.io/awijesundara/serviceops-server@sha256:ae3db567c8653ea0963cfbcab1b381188f19adb2c68c53451fee051a509255ad`, with the chart from the same tag.
- MicroK8s namespace `operations`, Helm revision **205**. Web/static edge, outbox worker and events service are ready. Helm test, health/readiness and deployed source hashes passed; recent application logs have no errors.
- Schema **20261016_0128** unchanged; **160 public tables, 487 tickets and 1,068 users** verified. PostgreSQL/uploads storage identities and bound volumes are preserved.
- Backup `serviceops-release-backup-20261016`, dump `/backups/serviceops-20261016T125142Z.dump`, restore-tested by `serviceops-release-restore-20261016` in a scratch database, then dropped.
- Public API: HTTP 200. Website login: HTTP 302 to the intended Cloudflare Access team.
- Signed deployment-pins commit `cb009edc721662c3cf4b05af1bbb85af9f4420e1`; [infrastructure CI passed](https://github.com/awijesundara/k8s/actions/runs/38905453052).

Release retention followed the owner's explicit instruction: **18 older releases and 19 older tags removed**, keeping v1.113.49. Source commit history and GHCR images are preserved.

[Machine-readable delivery evidence](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261016-review-fixes.json).

Physical-device Safari/iOS, real external identity-provider sign-in and a concurrent PostgreSQL demotion race were not exercised. PostgreSQL backup restoration, schema and live runtime checks were verified. The initial acceptance candidate was replaced by the published GHCR release.

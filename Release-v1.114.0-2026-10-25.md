# Governed release v1.114.0 — 2026-10-25

**v1.114.0 is published and deployed on MicroK8s Helm 259.** This minor release includes the accepted service ownership and interface work plus the [security/performance review corrections](Code-Review-2026-10-25). The two additive migrations already present in the accepted local candidate are now part of the signed release; production remains at Alembic head `20261023_0143`.

## Published source and artifacts

- Signed application commit: `8fd433672bbeab8229dcd0cd5b39cd1bf71eb332`.
- Workflow-generated release commit: `4fa5b6b1861c45b4248618159a89f71ea55a8640`.
- GitHub verifies both application/release commits and the annotated `v1.114.0` tag.
- Immutable image: `ghcr.io/awijesundara/serviceops-server@sha256:73c8b9fbf76880ecc3d2006e1bf02dc9e283ae3a76b4d86479f592b8ceb91f67`.
- All five published EL8, EL9, EL10, Fedora 43 and Fedora 44 RPMs passed clean hosted build/install tests. Their five checksum sidecars and all five provenance attestations were independently verified after download.

[Stable release](https://github.com/awijesundara/ServiceOps/releases/tag/v1.114.0) · [Successful governed workflow](https://github.com/awijesundara/ServiceOps/actions/runs/40150258745) · [Verification record](docs/evidence/release-v1.114.0-20261025/verified-release.json) · [RPM verification](docs/evidence/release-v1.114.0-20261025/rpm-verification.json).

The image signature, SLSA provenance and CycloneDX SBOM verify against the repository's trusted reusable workflow. GitHub certificates/attestations identify the **workflow-trigger commit `8fd4336`**, while the build checks out the generated release commit `4fa5b6b`. Those identities are recorded separately: the release checkout is independently established by the signed tag and **732 matching file hashes inside the immutable image and deployed pod**, rather than claiming the attestation context digest equals the release checkout. No OCI revision label is present. [Source manifest](docs/evidence/release-v1.114.0-20261025/source.json) · [Direct image check](docs/evidence/release-v1.114.0-20261025/image-source-check.log).

## Validation

- Hosted application suite: **2,288 passed, 244 skipped**; real PostgreSQL transaction/real-time checks: **32 passed**.
- Hosted browser/accessibility: **100 passed, 6 optional skips** in the smoke matrix; additional administration, incident, approval, filtering and project/control groups: **2 + 3 + 2 + 41 passed**.
- Source CodeQL, supply-chain, dependency-graph and governed release workflows all reached terminal success. The redundant automatic patch release was cancelled while the explicitly selected minor release completed; no extra patch version was published.
- Before publication, local application validation passed **2,290 tests** with 242 opt-in skips, plus the separately recorded PostgreSQL and browser checks.

[Hosted test totals](docs/evidence/release-v1.114.0-20261025/hosted-test-summary.json) · [Browser totals](docs/evidence/release-v1.114.0-20261025/hosted-browser-summary.json) · [Terminal release jobs](docs/evidence/release-v1.114.0-20261025/hosted-final.json) · [Source runs](docs/evidence/release-v1.114.0-20261025/source-runs.json).

## Live acceptance

Fresh backup `/backups/serviceops-v1-114-0-20261025T013259Z.dump` restored successfully into an isolated database before the Helm upgrade. Production retains **183 public tables, 490 tickets, 1,068 users and all six bound PVC identities**. The release chart is from the same signed tag as the image. All four application deployments are ready; health/readiness/liveness and the retained Helm test pass. All five new containers' complete logs contain no ERROR/CRITICAL entries or tracebacks. The website and metrics redirect to Cloudflare Access; the actual Access login hostname/path was verified. Public OpenAPI returns 200.

The maintained values file `/Volumes/project/k8s/serviceops-values-microk8s.yaml` records the released GHCR digest and restore-tested backup. Its signed infrastructure commit is `97d0d3c`. Unrelated presentation and infrastructure work was preserved.

[Acceptance](docs/evidence/release-v1.114.0-20261025/acceptance.json) · [Backup/restore](docs/evidence/release-v1.114.0-20261025/backup.log) · [Live checks](docs/evidence/release-v1.114.0-20261025/live.log) · [Retained Helm test](docs/evidence/release-v1.114.0-20261025/helm-test.log).

## Security findings and approved follow-up

After explicit user approval, **CodeQL alerts #53 (medium, redirect) and #54 (high, regex) are dismissed as false positives** with evidence-linked explanations. The custom redirect sanitizer rejects external/protocol-relative/backslash destinations; ten additional real route tests, including control-character variants, stayed on the application origin. The incident-number regex has a trailing digit run bounded at seven; measured failing inputs of 10,000 / 100,000 / 1,000,000 zeros took approximately 0.00053 / 0.00485 / 0.04490 seconds. This is documented false-positive disposition, not a code-fix claim. Verified GitHub API counts now show **zero open CodeQL, Dependabot and secret-scanning alerts**; this does not erase the separately documented OS-image advisories. [Approved alert dispositions](docs/evidence/release-v1.114.0-20261025/approved-alert-dispositions.json) · [Current alert counts](docs/evidence/release-v1.114.0-20261025/security-alerts.json) · [Full triage analysis](docs/evidence/release-v1.114.0-20261025/security-alert-triage.json) · [Redirect checks](docs/evidence/release-v1.114.0-20261025/redirect-triage.log) · [Regex measurements](docs/evidence/release-v1.114.0-20261025/regex-triage.json).

The hosted image gate passed for fixable HIGH/CRITICAL advisories. An independent full scan of the exact released image reports **44 HIGH, 72 MEDIUM, 96 LOW and 1 UNKNOWN package findings, with no fixes listed** in current scanner data. These unpatched OS advisories and the existing API-token pepper/application-secret rotation coupling remain tracked; no zero-vulnerability claim is made. [Full released-image findings](docs/evidence/release-v1.114.0-20261025/image-vulnerabilities.json). Live external identity providers, external AI-provider acceptance and a new sustained capacity rehearsal were not repeated.

The user explicitly approved deletion of the twelve older **v1.113.56–v1.113.67 releases and tags**, including their release assets. Cleanup is complete: **v1.114.0 is the sole GitHub release and sole remote/local tag**. Commit history, branches, backups and all GHCR package versions were preserved. The removed tag object IDs and completed deletions are retained in the [retention audit](docs/evidence/release-v1.114.0-20261025/retention-results.json). No application source, deployment or security ruleset was changed by this metadata cleanup.

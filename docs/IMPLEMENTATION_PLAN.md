# ServiceOps implementation plan

Started 2026-10-09; finalized 2026-10-10 (Asia/Tokyo). Scope: B-416–B-418, authorized review corrections and administration UI improvements. No schema change. GitHub publication was authorized on 2026-10-10 and is in progress; live deployment remains subject to the approval recorded below.

## Design and execution

| Step | Dependencies | Outcome | Status |
|---|---|---|---|
| 1. Reproduce | Current source and disposable database | Three isolated failing regression cases; review evidence | Complete |
| 2. Correct contract behavior | Step 1 | Retain selected references; stream/filter contracts with bounded rendered results; keep recipient-less notices retryable | Implemented |
| 3. Improve authority administration | Existing tenant/role/audit policies | Assigned users only; searchable Add user dropdowns and per-user removal; independent executive quorum changes | Implemented |
| 4. Preserve save context | Explicit validated section and group panel | POST/redirect/GET to the same page, open panel, visible accessible success message; no dependence on Referer | Implemented |
| 5. Verify | Steps 2–4 | Regression/security/full-suite checks, desktop/mobile browser and accessibility evidence | Complete |
| 6a. Publish governed release | Step 5, signed app and companion documentation commits | GitHub quality/security/browser gates, signed GHCR provenance and SBOM, RPM assets, stable release | In progress |
| 6b. Deliver locally | Step 5, fresh restore-tested backup, immutable image, idle Helm release | Helm --wait without --atomic; retained PVCs; migrations/readiness/workers/public access/log checks | Awaiting explicit deployment approval |
| 7. Close and clean | Verified results | Current backlog status and evidence; remove confirmed temporary artifacts; preserve credentials, data, backups and historical requirements | Complete |

## Administration UI convention

Permission assignment screens show assigned people, with searchable dropdowns to add eligible users and explicit removal controls. Do not enumerate every user with a Grant/Reject toggle. Keep role-level permission matrices where they express role policy rather than user assignment. Incremental changes preserve other assignments and approval rules. Save actions retain the originating page and open editor/group context and show a clear success confirmation; errors remain visible. Validate return targets on the server.

## Acceptance evidence

Local focused validation: 64 passed, 2 environment-gated skips. Localization and regression gate: 53 passed. Real Chromium at 1440×1000 and 390×844: 2 passed with CSRF enabled, keyboard picker selection, assignment/removal, same-page group save, visible confirmation in the viewport, no page errors, no horizontal overflow, and no axe WCAG A/AA violations on CCB/executive pages. Production-image Python 3.14 smoke: login and CCB/executive/contracts routes passed against disposable SQLite with external networking disabled. Ruff, JavaScript syntax, generated localization inventory, Helm lint and document anchor checks pass.

The first complete local Python 3.12 run recorded 1,640 passes, 135 skips and one stale generated localization source failure; source.json was regenerated and its focused gate passed. The first Python 3.14 container run recorded 1,638 passes, 137 skips and one stale generated dark-theme failure after the confirmation styles changed; dark.css was regenerated. The final clean Python 3.14 container suite passed: **1,640 passed, 137 environment-gated skips, 15 warnings**, with two workers and external networking disabled. The 100-executive cap regression is included. These intermediate runs are retained as historical diagnostic evidence and are not claimed as fully passing.

Pre-upgrade backup: serviceops-backup-review-20261009:/backups/serviceops-20261009T131054Z.dump. Restore into disposable serviceops_review_restore_20261009 succeeded: Alembic 20261009_0117, 131 public tables, 21 tickets, 8 users; the test database was dropped. PostgreSQL, uploads and backups PVC UIDs were recorded before upgrade.

Production user data is excluded from mutation tests. External-provider, authenticated public-browser/SSO and other environment-gated tests remain separate verification gaps.

## Continuing work

[Current outstanding work](BACKLOG.md) retains unresolved requirements and verification gaps. [Historical engineering and AI plans](ENGINEERING_REFERENCE.md) remain reference evidence; previous dates, release versions and estimates do not represent current deployment state.

## Deployment handoff

Status: ready for deployment, awaiting explicit user approval. Automatic approval review rejected the Helm upgrade and accompanying workspace values edit because fixes did not explicitly authorize mutation of the live MicroK8s release. No upgrade command ran; the existing release was not changed by this work. Approval is required before the rolling application/worker replacement, which can temporarily affect availability.

Validated acceptance image: `localhost:32000/serviceops-server@sha256:4cec9a405a11c1f9d41d0ddb7b419dc345231a2a0dfdd190e88663fe8f7a362a` (linux/amd64, application source 1.113.12). Manifest and all transferred blobs were checksum-verified. Local registry tag: `review-20261009-ui`. This is a temporary local acceptance candidate, not a governed GHCR release.

The existing Helm release is revision 166, deployed, chart 1.113.12. No concurrent Helm deployment or pending revision was observed at handoff. After approval, repeat those checks and refresh/restore-test the backup if the delay warrants it. Use the current live values with --reuse-values and override only the image and fresh backup reference; update the corresponding fields in k8s/serviceops-values-microk8s.yaml. Deploy with --wait, without --atomic. The source has no schema change; expected head remains 20261009_0117.

```sh
helm upgrade serviceops /Volumes/project/ServiceOps/charts/serviceops -n operations --reuse-values \
  --set-string image.repository=localhost:32000/serviceops-server \
  --set-string image.tag=review-20261009-ui \
  --set-string image.digest=sha256:4cec9a405a11c1f9d41d0ddb7b419dc345231a2a0dfdd190e88663fe8f7a362a \
  --set-string database.backupReference=serviceops-backup-review-20261009:/backups/serviceops-20261009T131054Z.dump \
  --wait --timeout 10m
```

After rollout, verify web and worker readiness, /health, /ready, Alembic head, the retained Helm test, Cloudflare Access, complete filtered new-pod error logs and retained PVC UIDs. Candidate live verification remains pending; existing deployment health is not candidate acceptance evidence.

Storage recorded before the blocked upgrade: PostgreSQL `98d163e8-3b67-4493-8ea8-ff93a98c8b91`; uploads `9b769f9f-d117-4303-81c2-2e6fe2dc029e`; backups `8c141535-0b99-423e-a795-41a493038cc0` (all Bound).

Cleanup: duplicate active backlog rows consolidated into 234 unique historical/current IDs; previous requirements and stable anchor destinations retained in the single frozen history file. Disposable restore Jobs and QA image removed; source caches and temporary build/export scripts cleared. The verified backup, production data, credentials and final acceptance image remain available. Administration UI convention was saved in the user-requested memory update note.

Final raw evidence: [Python 3.14 suite](evidence/20261010-serviceops-review/python314-suite.log), [desktop/mobile browser](evidence/20261010-serviceops-review/browser.log), [focused regressions](evidence/20261010-serviceops-review/focused.log), [localization](evidence/20261010-serviceops-review/localization.log), [immutable image](evidence/20261010-serviceops-review/acceptance-image.json). Existing live /health and /ready remain HTTP 200; public Cloudflare Access returns HTTP 302. Those checks refer to the unchanged existing release.

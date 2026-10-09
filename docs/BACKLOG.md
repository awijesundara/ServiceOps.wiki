# ServiceOps current backlog

Updated 2026-10-10 (Asia/Tokyo). This register separates current work from historical evidence.
Implementation and verification are separate states; an older “Verified” entry does not prove the current deployment or every external dependency.

- [Current implementation plan](IMPLEMENTATION_PLAN.md)
- [Complete historical requirements, decisions and evidence](BACKLOG_HISTORY_20261009.md)

<a id="section-backlog"></a>

## Current delivery

| ID | Priority | Status | Work / acceptance |
|---|---|---|---|
| B-416 | P1 | Released v1.113.13; deployment awaiting approval | Preserve supplier/owner/CI selections outside picker limits; filter contracts before the display limit; retry notices when no recipient exists. |
| B-417 | P2 | Released v1.113.13; deployment awaiting approval | CCB/executive assigned-user lists and searchable Add user dropdowns; per-user removal; validated same-page returns; open group retention and visible save confirmation. |
| B-418 | P2 | Complete | Consolidate this register and implementation plan, retain historical evidence, remove verified disposable artifacts, and record the administration UI convention. |

## Outstanding work and verification

These statuses are carried from the last recorded register entry. They require fresh evidence before promotion to Verified. Historical dependency or publication requests are not authorization for this delivery.

| ID | Priority | Recorded status | Scope |
|---|---|---|---|
| B-001 | P0 | Implemented | Remove demo mode/personas/sample seeding/default passwords; fresh-install and cleanup tests pass. [History](BACKLOG_HISTORY_20261009.md). |
| B-004 | P0 | In progress | Tenant-specific chained HMAC evidence, correlation, database mutation denial, verification-gated signed export and adversarial tests are implemented [History](BACKLOG_HISTORY_20261009.md). |
| B-005 | P0 | In progress | Central object policies and adversarial coverage protect ticket, request, approval-chain, attachment, enterprise/problem, analytics and search surfaces, plus a validated fail-closed Git-backed field-projection registry [History](BACKLOG_HISTORY_20261009.md). |
| B-006 | P0 | Implemented | File-mounted bootstrap secrets, bootstrap-password exclusion from workers, split Kubernetes bootstrap/runtime Secrets, retirement tooling, credential rotation [History](BACKLOG_HISTORY_20261009.md). |
| B-007 | P0 | In progress | Digest-pinned images, full-SHA-pinned CI actions, Trivy blocking, CycloneDX SBOM, keyless Cosign signing, SLSA/SBOM attestations, Sigstore admission enforcement [History](BACKLOG_HISTORY_20261009.md). |
| B-008 | P0 | Open | Run penetration test and remediate critical/high findings. [History](BACKLOG_HISTORY_20261009.md). |
| B-009 | P0 | In progress | SHA-256 recovery-set manifests, archive traversal protection, isolated logical restore, non-destructive `pg_basebackup` + continuous-WAL rehearsal [History](BACKLOG_HISTORY_20261009.md). |
| B-010 | P0 | In progress | Guarded candidate-image rehearsal, pre-upgrade recovery set, migration gate, Kubernetes retains five revisions with `maxUnavailable: 0` [History](BACKLOG_HISTORY_20261009.md). |
| B-200 | P0 | In progress | Decompose BP-001 into atomic requirements and governed release epics (ADR-010–019). [History](BACKLOG_HISTORY_20261009.md). |
| B-202 | P0 | In progress | Default tenant creation, 15 tenant-owned roots backfilled, tenant-aware query conventions [History](BACKLOG_HISTORY_20261009.md). |
| B-203 | P0 | In progress | First stable bounded interface `serviceops_core.security` [History](BACKLOG_HISTORY_20261009.md). |
| B-204 | P0 | In progress | REST v1 tenant/user-bound clients, scopes, cursor pagination, idempotent writes, OpenAPI, live docs at `/api/v1/docs` [History](BACKLOG_HISTORY_20261009.md). |
| B-206 | P0 | Implemented | Git-backed impact/urgency matrix, documented priority overrides, business schedules, SLA lifecycle evidence, breach escalation. [History](BACKLOG_HISTORY_20261009.md). |
| B-207 | P0 | Implemented | Git-backed workflow packages, immutable versions, state-entry jobs, retries/dead-letter. [History](BACKLOG_HISTORY_20261009.md). |
| B-208 | P0 | Implemented | Durable wait cursors, per-workflow rate limits, manual/API/SLA triggers, idempotency, dead-job replay. [History](BACKLOG_HISTORY_20261009.md). |
| B-209 | P0 | Implemented | Reusable subflows, tenant-aware recurring schedules, SKIP LOCKED scheduler claims. [History](BACKLOG_HISTORY_20261009.md). |
| B-210 | P0 | Implemented | Credential auth-version invalidation, mounted bootstrap-secret loading, split Kubernetes Secrets. [History](BACKLOG_HISTORY_20261009.md). |
| B-211 | P0 | Implemented | Local-auth login lockout with audited events. [History](BACKLOG_HISTORY_20261009.md). |
| B-230 | P0 | Implemented | Migration rehearsal script derives head/prior revision dynamically instead of hardcoding. [History](BACKLOG_HISTORY_20261009.md). |
| B-231 | P0 | Implemented | `tenant_context_id()` fails closed instead of defaulting to tenant 1 [History](BACKLOG_HISTORY_20261009.md). |
| B-239 | P0 | Implemented | `.dockerignore` now excludes `backups/`, `.installer-state/`, etc [History](BACKLOG_HISTORY_20261009.md). |
| B-242 | P0 | Implemented | Authlib CVE-2026-27962 fix. [History](BACKLOG_HISTORY_20261009.md). |
| B-244 | P0 | Implemented | Dependency audit sweep (Flask/Authlib/requests/Werkzeug/pytest), secure-cookie default fix for `compose.external-db.yaml`/`.env.example`, digest-pinning support in `build-dist.sh`. [History](BACKLOG_HISTORY_20261009.md). |
| B-323 | P0 | Implemented | ServiceOps 1.67.0 browser-quality and search-performance release [History](BACKLOG_HISTORY_20261009.md). |
| B-326 | P0 | Implemented | ServiceOps 1.69.0 and iOS 1.2.0 biometric and passkey authentication [History](BACKLOG_HISTORY_20261009.md). |
| B-327 | P0 | Implemented | ServiceOps 1.70.0 / iOS 1.3.0 mobile workspace expansion [History](BACKLOG_HISTORY_20261009.md). |
| B-335 | P0 | Implemented (login-only milestone) | Direct follow-up to [[B-331]]/[[B-334]]: user pushed back hard after seeing the side-by-side IPFS demo stack still ran a `db` (Postgres) container -- "why do we have a db for ipfs version [History](BACKLOG_HISTORY_20261009.md). |
| B-350 | P0 | Implemented | Kubernetes database-loss prevention and truthful settings cleanup [History](BACKLOG_HISTORY_20261009.md). |
| B-364 | P0 | Open | Cluster API authorization is `AlwaysAllow` (RBAC not enforced) -- decision needed. Found 2026-09-20 during a cross-project security review: on the production MicroK8s cluster a service account that does not exist is allowed… [History](BACKLOG_HISTORY_20261009.md). |
| B-022 | P1 | Implemented | Ticket lists/forms/activity/attachments/checklists; pagination/saved-filter/malware-scanning gaps remain. [History](BACKLOG_HISTORY_20261009.md). |
| B-024 | P1 | Implemented | Post-install branding/settings/logo. [History](BACKLOG_HISTORY_20261009.md). |
| B-030 | P1 | Implemented | Named team managers, explicit CCB approver authority and approval chains. [History](BACKLOG_HISTORY_20261009.md). |
| B-031 | P1 | Implemented | Core INC/PRB/PTASK/CHG/CTASK/REQ/RITM/SCTASK lifecycle and relationship network, known errors, major-incident extension. [History](BACKLOG_HISTORY_20261009.md). |
| B-032 | P1 | Implemented | Primary/affected CI and impacted-service task relationships, CI-aware conflict detection, `/cmdb` manual CI+relationship CRUD, `PUT /api/v1/cmdb/configuration-items` (`cmdb:write`), `tools/cmdb_sync_agent.sh` [History](BACKLOG_HISTORY_20261009.md). |
| B-033 | P1 | Implemented | Multi-RITM requests, multiple independently assigned SCTASKs, sequential/parallel task control, closure roll-up, approvals and SLAs. [History](BACKLOG_HISTORY_20261009.md). |
| B-050 | P1 | Implemented | Docker bundled/external PostgreSQL deployment; restore/rolling-upgrade proof pending completion. [History](BACKLOG_HISTORY_20261009.md). |
| B-051 | P1 | Implemented | Helm HA scaffolding; real multi-zone cluster validation pending. [History](BACKLOG_HISTORY_20261009.md). |
| B-052 | P1 | Open | Add supported object storage for attachments, antivirus scanning, encryption and retention. [History](BACKLOG_HISTORY_20261009.md). |
| B-061 | P1 | Implemented | LDAP/Keycloak/local admin plus AD-group-to-team login sync; representative external validation pending. [History](BACKLOG_HISTORY_20261009.md). |
| B-062 | P1 | Open | Add MFA policy integration, SCIM lifecycle, session inventory/revocation and emergency access controls. [History](BACKLOG_HISTORY_20261009.md). |
| B-070 | P1 | Open | Metrics, structured logs, traces, alerting, SLO dashboards, capacity model and runbooks. [History](BACKLOG_HISTORY_20261009.md). |
| B-071 | P1 | Open | Load/soak/failover tests with published targets. [History](BACKLOG_HISTORY_20261009.md). |
| B-080 | P1 | Open | Accessibility audit to WCAG 2.2 AA. [History](BACKLOG_HISTORY_20261009.md). |
| B-090 | P1 | Open | Data classification, retention, legal hold, privacy export/deletion and regional controls. [History](BACKLOG_HISTORY_20261009.md). |
| B-130 | P1 | In progress | Durable outbox, worker coordination, bounded retry, SMTP/webhooks/Teams, encrypted secrets, delivery evidence, monitoring ingestion [History](BACKLOG_HISTORY_20261009.md). |
| B-205 | P1 | Implemented | Installable PWA manifest, privacy-safe shell-only service worker. [History](BACKLOG_HISTORY_20261009.md). |
| B-220 | P1 | Implemented | `/work/tasks` unified CTASK/PTASK/EVTASK/SCTASK queue; `/manager/portal`. [History](BACKLOG_HISTORY_20261009.md). |
| B-221 | P1 | Implemented | Dashboard "Assigned to me"/SLA breach/Incidents tiles, admin-toggleable [History](BACKLOG_HISTORY_20261009.md). |
| B-222 | P1 | Implemented | Notifications carry target links. [History](BACKLOG_HISTORY_20261009.md). |
| B-223 | P1 | Implemented | Team-to-team reassignment for incidents/changes, restarting change approval. [History](BACKLOG_HISTORY_20261009.md). |
| B-224 | P1 | Implemented | Type-ahead lookups for CIs and cross-record references. [History](BACKLOG_HISTORY_20261009.md). |
| B-232 | P1 | Implemented | Reapproval notification deduplication. [History](BACKLOG_HISTORY_20261009.md). |
| B-233 | P1 | Implemented | Secure session cookie defaults with explicit insecure-cookie escape hatch. [History](BACKLOG_HISTORY_20261009.md). |
| B-234 | P1 | Implemented | Open-redirect guard on `UserPreference.start_page`. [History](BACKLOG_HISTORY_20261009.md). |
| B-235 | P1 | Implemented | Content-Security-Policy header [History](BACKLOG_HISTORY_20261009.md). |
| B-236 | P1 | Implemented | Webhook DNS-rebinding/redirect-SSRF re-validation per hop [History](BACKLOG_HISTORY_20261009.md). |
| B-237 | P1 | Implemented | Gunicorn timeout/worker-recycling configuration [History](BACKLOG_HISTORY_20261009.md). |
| B-238 | P1 | Implemented | Version-string alignment across installer/Compose/Helm/env examples. [History](BACKLOG_HISTORY_20261009.md). |
| B-241 | P1 | Implemented | `tools/load_test_fixture.py` excluded from the production image [History](BACKLOG_HISTORY_20261009.md). |
| B-249 | P1 | In progress | Notification read-state, profile AD-sync display, required-field-asterisk consistency, change-plan-edit state guard. [History](BACKLOG_HISTORY_20261009.md). |
| B-253 | P1 | Implemented | Whole-app audit plus CMDB depth/hardening pass, driven by a request to make the CMDB "well detailed" and fix cross-cutting code-quality/performance/stability/security issues found along the way [History](BACKLOG_HISTORY_20261009.md). |
| B-352 | P1 | Implemented | Professional outbound communication: provider-neutral SMTP plus Google Workspace relay, app-password and OAuth 2.0 modes; guided Google Chat, Telegram bot, Slack, Microsoft Teams, Discord, signed webhook and audit-only SIEM con… [History](BACKLOG_HISTORY_20261009.md). |
| B-354 | P1 | Implemented, hosted pipeline pending | Cloudflare Access single sign-on: when `CLOUDFLARE_ACCESS_TEAM_DOMAIN`/`CLOUDFLARE_ACCESS_AUD` are configured, `/login` verifies the edge-forwarded `Cf-Access-Jwt-Assertion` JWT (RS256 signature against Access's own JWKS via `j… [History](BACKLOG_HISTORY_20261009.md). |
| B-402 | P1 | Implemented | Install-wide platform settings under multiple tenants [History](BACKLOG_HISTORY_20261009.md). |
| B-403 | P1 | Implemented | Reviewable repair for incident categories reset to "General" by the empty category picker (5f86c1c until 1.104.11, see B-397): `tools/repair_reset_categories.py`, dry run by default, `--apply` to commit [History](BACKLOG_HISTORY_20261009.md). |
| B-404 | P1 | Implemented | AI privacy hardening after the product owner asked whether other people could read their data through AI chat using the owner's Gemini key (they cannot: evidence is retrieved server-side under the asker's identity, and conversa… [History](BACKLOG_HISTORY_20261009.md). |
| B-405 | P1 | Implemented | NetBox import reported "Completed" without importing anything (product owner report, 2026-09-28) [History](BACKLOG_HISTORY_20261009.md). |
| B-100 | P2 | Implemented | Administrator post-deployment settings; extend to workflows/numbering/states/notifications/policy versioning. [History](BACKLOG_HISTORY_20261009.md). |
| B-120 | P2 | Open | Guided tours and contextual help with versioned content and role targeting. [History](BACKLOG_HISTORY_20261009.md). |
| B-121 | P2 | Open | Configurable workspace/page builder. [History](BACKLOG_HISTORY_20261009.md). |
| B-225 | P2 | Open | Git history predates 2026-07-27; not recoverable further back. [History](BACKLOG_HISTORY_20261009.md). |
| B-240 | P2 | Implemented | Removed dead dark-mode CSS (ADR-012 light-only). [History](BACKLOG_HISTORY_20261009.md). |
| B-243 | P2 | Implemented | RPM packaging alternative to `git clone`. [History](BACKLOG_HISTORY_20261009.md). |
| B-264 | P2 | Implemented | Login page never rendered an uploaded company logo — `login.html` always rendered hardcoded initials (`{{ company_name[:2] / upper }}`) even though `has_company_logo`/`company_logo()` were already wired up and used correctly by t… [History](BACKLOG_HISTORY_20261009.md). |
| B-266 | P2 | Implemented | Three requests from live use [History](BACKLOG_HISTORY_20261009.md). |
| B-269 | P2 | Implemented | Documentation catch-up for [[B-265]]/[[B-266]]/[[B-267]]/[[B-268]], which shipped real features and fixes without their corresponding manual/API-reference updates at the time [History](BACKLOG_HISTORY_20261009.md). |
| B-270 | P2 | Implemented | Per explicit user direction, amended `CLAUDE.md`'s "Documentation control" section (in both this repo and `ServiceOps`, which keep identical copies) to carve out `docs/API_REFERENCE.md` as the one deliberate exception to "this … [History](BACKLOG_HISTORY_20261009.md). |
| B-271 | P2 | Implemented | Agentless CMDB discovery, requested by the user in GLPI/FusionInventory terms ("automatically detect all the connected resources, switches, hardware.. [History](BACKLOG_HISTORY_20261009.md). |
| B-263 | P3 | Implemented | Sidebar navigation used a native OS scrollbar (thick, gray, non-transparent) whenever the item list overflowed vertically, and lacked an explicit `overflow-x` rule, so a second horizontal scrollbar could also appear — visually … [History](BACKLOG_HISTORY_20261009.md). |
| B-331 | P3 | Implemented (experimental) | User requested an optional, install-time-selectable database-less deployment mode using IPFS instead of PostgreSQL, with "better user authentication and recovery" and the explicit constraint that it ship in the same codebase, n… [History](BACKLOG_HISTORY_20261009.md). |

## Historical verified work

Retained for traceability. Current acceptance is recorded in the implementation plan; do not use old release numbers or test counts as live state.

| ID | Priority | Recorded status | Scope |
|---|---|---|---|
| B-415 | P1 | Historical verified | B-415 in-cluster webhook receivers (2026-10-09): `WEBHOOK_INTERNAL_HOSTS` (chart `proxy.webhookInternalHosts`) lets administrator-configured webhooks reach listed in-cluster hosts over http:// and private addresses (loopback an… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-414 | P1 | Historical verified | B-414 serial-number CI lookup and approver groups (2026-10-09): CI pickers and the browse dialog match serial numbers (exact serial first, wildcards escaped) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-413 | P1 | Historical verified | B-413 rack location on tickets (2026-10-09): Tickets whose configuration item has a rack placement show "Rack B4-12 · Tokyo DC1 · U22, front" under Configuration item, the rack and U position on each Affected CIs row, and the C… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-411 | P2 | Historical verified | Documentation refresh (2026-10-08, v1.113.4): recaptured all 28 manual screenshots and the README images from a fresh demo instance, regenerated the platform manual PDF, and noted the per-user theme, ticket attachment drag-and-… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-410 | P1 | Historical verified | Security review corrections (2026-10-03, v1.110.1) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-409 | P1 | Historical verified | Governed release and footprint corrections (v1.110.0, 2026-10-03) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-408 | P2 | Historical verified | AI-drafted ticket notes shown with structure and an "In collaboration with AI" tag (v1.110.0) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-407 | P2 | Historical verified | CMDB rack equipment images and conservative identification (v1.110.0): NetBox → exact bundled model → original local front/rear type illustrations for 13 categories plus unknown equipment; role/class/model/name evidence is visible [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-406 | P1 | Historical verified | SCIM project-review corrections (2026-10-02): pathless add/replace deactivation now applies attributes and immediately revokes sessions; duplicate email updates return 409 uniqueness with transactional rollback, including datab… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-401 | P2 | Historical verified | `app.py` decomposition (CLAUDE.md review priority 13): all 226 routes moved out of `create_app()` into ten modules under `serviceops_core/web/` (platform, auth, api, workspace, tickets, service_requests, cmdb, knowledge, client… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-400 | P2 | Historical verified | Embedded read-only MCP server at POST /api/v1/mcp (serviceops_core/mcp.py, mcp_tools.py), shipped in the application image/chart/RPMs rather than as a separate service [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-399 | P1 | Historical verified | ITIL categorisation alignment per docs/ITIL_V5_CATEGORISATION.md (product owner's ITIL Version 5 guidance; aligned with, not certified) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-398 | P1 | Historical verified | Second whole-app review pass (security, authorization, performance, correctness, packaging) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-397 | P1 | Historical verified | Re-check of CLAUDE.md's "Current review priorities" list against current source, requested as a general "review the project and fix any issues" pass [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-396 | P2 | Historical verified | Correction to B-394/B-395's version numbers: both entries describe a real local build/deploy (each is explicit that it bypassed hosted CI, commit, push, tag, and publication), but "1.104.2"/"1.104.3" were only ever local versio… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-395 | P2 | Historical verified | Redesigned the dedicated expanded AI chat page to match the supplied two-column reference: a persistent white assistant rail with new conversation, memory, and recent history controls; a large blue-to-lilac conversation canvas;… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-394 | P2 | Historical verified | Reworked the ServiceOps AI chat into the requested compact floating messenger layout while retaining ServiceOps identity and all existing security and access controls [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-393 | P2 | Historical verified | Chat widget UI feedback from live-testing (JapanNext deployment, now working after adding the missing AI worker pod -- that fix was operator-side, not a code change: the standalone Kubernetes manifests there never included a `p… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-392 | P1 | Historical verified | Two issues from live-testing with several Gemini connections and a new outbound proxy configured [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-391 | P2 | Historical verified | Two fixes from live-testing the AI chat [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-390 | P1 | Historical verified | Make outbound-network policy consistent across ServiceOps [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-389 | P2 | Historical verified | Fresh whole-application audit requested 2026-09-24 against deployed 1.101.6 [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-388 | P2 | Historical verified | Follow-up review of [[B-387]] plus a repo-status fix, both requested in the same "review the whole project, Codex isn't doing anything" pass [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-387 | P0 | Historical verified | Expand authorized AI evidence without weakening privacy [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-386 | P0 | Historical verified | Fixed a real hallucination the user hit live: chat repeatedly told them a ticket-comment action was "prepared for review" when none existed -- no button appeared, approving did nothing [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-377 | P1 | Historical verified | Administrator chat actions (Codex agent implementation, reviewed and finished 2026-09-22): extends the existing human-approved AIAction framework (previously one action: turn an investigation into a ticket comment) to ticket st… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-376 | P1 | Historical verified | Assistant should work with the whole product; chat and admin UI clean-up (user report with screenshots and transcript, 2026-09-21, prompt follow-up 2026-09-22) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-375 | P1 | Historical verified | Get the most out of provider free tiers automatically (user request 2026-09-21, with the Google AI Studio rate-limit table) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-374 | P1 | Historical verified | Assistant usefulness, authority and memory (user transcript review, 2026-09-21) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-373 | P1 | Historical verified | Admin AI page and search fixes (user report, 2026-09-21, screenshot of the Gemini edit dialog) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-372 | P1 | Historical verified | Adding a Gemini key failed (user report, 2026-09-21) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-371 | P2 | Historical verified | CI maintenance (2026-09-21): the supply-chain workflow and its sibling workflows still pinned action versions from early September [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-370 | P2 | Historical verified | Whole-AI-code review pass (2026-09-21) after 1.97.0 was deployed and verified live (Helm revision 92, migration 0098, digest equals the governed image) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-369 | P1 | Historical verified | Multiple AI services with privacy-aware routing (user request 2026-09-21) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-368 | P1 | Historical verified | Model-aware request budgets, signed discovery, and a governance gap (2026-09-20) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-367 | P1 | Historical verified | Universal AI connection (user request 2026-09-20, after connecting a llama.cpp-on-Radeon Mac by hand and hitting "This endpoint has not been allowlisted by the deployment operator" with no hint what to do or which model to … [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-366 | P1 | Historical verified | AI 2.0: live streaming answers, visible reasoning, and a role-scoped chat assistant (user request 2026-09-20) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-365 | P1 | Historical verified | Self-hosted AI on CPU exceeds ServiceOps' provider time limit [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-363 | P1 | Historical verified | Cross-project security review (2026-09-20) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-361 | P1 | Historical verified | User reported being unable to deploy ServiceOps to Kubernetes through a Sonatype Nexus registry proxy and asked to make signature verification optional to unblock it; investigation found the real cause wasn't verification at al… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-360 | P1 | Historical verified | Self-runnable slice of B-080's WCAG 2.2 AA audit: axe-core (already wired into `tests/test_e2e_smoke.py`) catches static DOM issues but not real keyboard operability, focus order/visibility, reduced-motion behavior, or exact-32… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-359 | P0 | Historical verified | Three account-deactivation/lockout bypasses found during a whole-project security audit (2026-09-13), all fixed with regression tests [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-358 | P0 | Historical verified | Production integrity gap found during a whole-project review (2026-09-12/13): MicroK8s namespace `operations` is currently running a build tagged `1.87.11` that is not the governed release of that version [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-357 | P0 | Historical verified | Restructured the two primary operator/user documents -- `docs/OPERATIONS_MANUAL.md` (the source for the public `docs/ServiceOps_Complete_Platform_Manual.pdf`) and `docs/DEPLOYMENT.md` -- after the user reported both as "too muc… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-356 | P0 | Historical verified | UI-polish and defect-fix arc spanning `v1.87.7` through `v1.87.10`, each independently released and deployed to MicroK8s namespace `operations` this cycle [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-355 | P0 | Historical verified | Deep review-and-fix pass (commit `28785d1`) plus its governed release and MicroK8s deployment [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-353 | P0 | Historical verified | Fixed the root cause of "no notifications arrive on any configured channel (e.g [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-351 | P0 | Historical verified | Kubernetes delivery maturity: configurable zero-unavailable rolling updates and drain timing; optional Argo Rollouts canary analysis; Argo CD GitOps example with self-heal and safe no-prune policy; strict feature kill switches;… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-349 | P0 | Historical verified | External synchronization outage prevention [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-348 | P0 | Historical verified | Proactive post-release anomaly audit [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-347 | P0 | Historical verified | Screenshot-driven Kubernetes delivery hardening [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-346 | P0 | Historical verified | Screenshot-driven LDAP relationship extension [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-345 | P0 | Historical verified | Administrator-controlled directory completeness, signed audit security context, and expanded NetBox contract compatibility [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-344 | P2 | Historical verified | App-wide fade/reveal animation and scroll-affordance fix, backfilled here per this repo's own documentation-control rule after being implemented as an ad-hoc UI request not tied to an existing tracked item [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-343 | P1 | Historical verified | RunOps/FlowOps integration gap: `GET /api/v1/tickets/{number}/ctasks` (added v1.84.0, undocumented here until now) let a companion app read a change's task list but never write it back, so completing a CTASK's underlying work i… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-342 | P0 | Historical verified | Catalog approval policy correction prompted by a real report that approval-required requests did not reach the requester's line manager when that manager had only been provisioned from AD/LDAP and had never logged in, with inte… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-341 | P0 | Historical verified | Reviewed and production-hardened the recent offline tooling branch, then published it through the automatic governed pipeline [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-340 | P0 | Historical verified | Made the full governed release lifecycle automatic for every accepted ServiceOps change [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-339 | P0 | Historical verified | ServiceOps 1.78.4 professional installation and fully automated governed-release improvement [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-338 | P0 | Historical verified | Replaced the B-335 login-only IPFS milestone with a complete IPFS-authoritative application mode [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-337 | P0 | Historical verified | Direct follow-up to [[B-336]]: user reported that after signing into IPFS mode at `localhost:8081/ipfs-home`, navigating to `localhost:8081/` (without signing out) gave "An unexpected error occurred." Reproduced live and read t… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-336 | P0 | Historical verified | Direct follow-up to [[B-335]]: user reported "localhost:8081 give me Internal Server Error" immediately after that milestone shipped [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-334 | P0 | Historical verified | Direct follow-up to [[B-331]]: user asked to deploy the IPFS/database-less mode on a separate port (8081) specifically so both modes could be tested side by side against the main Postgres-mode deployment [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-333 | P1 | Historical verified | Completed the previously disclosed but unreviewed mobile ticket-attachment surface in ServiceOps 1.71.2 and aligned it to the current iOS viewer contract [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-332 | P2 | Historical verified | User reported the iOS app's users (built at `XCode_Development/ServiceOps`) never appeared in System Health -> Active users, despite actively using the app [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-330 | P2 | Historical verified | Canonical three-asset ServiceOps identity release for ServiceOps 1.70.3 and iOS 1.3.2 (build 8) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-329 | P2 | Historical verified | Shared application-icon release: the user-approved blue/cyan network-cube artwork is prepared as an opaque, padded 1024 px master on deep navy and applied consistently to ServiceOps 1.70.2 and iOS 1.3.1 (build 7) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-328 | P1 | Historical verified | ServiceOps 1.70.1 mobile discoverability, documentation, and release-evidence update [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-325 | P0 | Historical verified | ServiceOps 1.68.1 and iOS 1.1.1 sensitive-file hygiene review [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-324 | P0 | Historical verified | ServiceOps 1.68.0 native mobile user authentication [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-322 | P2 | Historical verified | Four more live-reported organization complaints, fixed together: (1) "automation rules and scheduled automation rules goes to the same page [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-321 | P2 | Historical verified | Direct follow-up to [[B-320]]: user reported live, after actually using the newly-split settings pages, that "some are not visible with the whole screen, it just compacts ugly," and asked for every page to be re-visited and con… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-320 | P2 | Historical verified | Direct follow-up to [[B-319]]: user rejected the real, correctly-working tab-switching from B-319 outright -- "still not good.. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-319 | P2 | Historical verified | Direct follow-up to [[B-318]]: user said Platform settings and Service delivery & governance still felt like "all of them are together and unable to track different categories," and pointed out duplicate links "here and there."… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-318 | P2 | Historical verified | User asked for small, deeply-nested admin components to be searchable (their own example: "LDAP directory sync," a sub-section 200+ lines into the Service delivery & governance mega-page with no menu entry anywhere), and for th… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-317 | P1 | Historical verified | User asked to review the whole app for the same class of bug found in [[B-316]] (a control that appears to do something but has zero real effect, with no warning) -- said plainly they'd "started losing trust" after catching bug… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-316 | P2 | Historical verified | User reported that granting agent/manager the `administer`, `security_administer`, and `platform_administer` actions on `/admin/roles` had no effect -- they still couldn't see the admin panel, and asked whether this was expected [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-315 | P0 | Historical verified | User reported live, mid-session, that a role permission change in `/admin/users` "seems not working." Reproduced against a real fixture account on the live deployment before touching any code: an account holding only `agent` (v… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-313 | P3 | Historical verified | User asked to update all screenshots and documents, reporting they were "out of sync now" following [[B-312]]'s login fix [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-312 | P2 | Historical verified | User reported (with a screenshot of Google's own account-creation UX as the target model) that AD/LDAP sign-in only accepted a bare username -- typing "username@companyname.com" (UPN) or "CORP\username" (down-level logon name),… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-311 | P3 | Historical verified | User asked to review ServiceOps "every inch" for real bugs, and separately check whether progress reports/docs are up to date [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-310 | P3 | Historical verified | User asked for a review of every backlog item to confirm "Verified"/"Implemented" claims still hold against current source, not just the prose [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-309 | P2 | Historical verified | User asked that Client Management get "a dedicated email address that will automatically fetch the email so that we can give a better service," with a dedicated admin configuration page, explicitly requesting research into how … [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-308 | P2 | Historical verified | Phases 2-7 (the remainder) of the Client Management build-out started in [[B-307]], delivered in one continuous pass per explicit user instruction ("complete phase 2 to 7 continuously"), each phase still independently built/tes… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-307 | P2 | Historical verified | Phase 1 of a larger, user-requested Client Management build-out toward Zendesk-style agent workflow (saved Views, Macros, per-org SLA policies, Triggers) plus deep admin configuration (custom fields, per-org access control, bra… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-306 | P2 | Historical verified | Two small reported issues, fixed together [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-305 | P0 | Historical verified | User hit a real, reproducible bug from live use: set a change freeze window, tried to schedule a Change inside it (correctly rejected), then -- without reloading the page -- edited the date outside the freeze and resubmitted fr… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-304 | P1 | Historical verified | User asked for a self-review of the whole project against CLAUDE.md's "Current review priorities" and to fix items #4, #5, #9, #13, #15 plus whatever else the review turned up, shipping only after deep verification [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-303 | P1 | Historical verified | Immediate live-use follow-up to [[B-302]]'s roles/health/client-management batch, reported with a screenshot: clicking a device inside the CI edit page's compact "Rack & network placement" preview opened what looked like the en… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-302 | P2 | Historical verified | Five reported issues from live use, all fixed in one batch [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-301 | P3 | Historical verified | User flagged the [[B-300]] "Rack placement" panel on the CI detail page as "so ugly" and asked the same page also show switch-to-server network connections [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-300 | P3 | Historical verified | Immediate follow-up to [[B-299]]: user asked that "each host should be clickable in cmdb, and when you click if it has some rack information, it should show." Root-caused: `templates/cmdb.html`'s CI list rendered every name as … [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-299 | P2 | Historical verified | User asked for a GLPI-style physical rack visualization for CMDB servers (shared a real GLPI/Verdanadesk screenshot: front/back elevation, a power-unit/PDU sidebar, space/weight/power stats), with rack and position data "added … [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-298 | P3 | Historical verified | User flagged the forgot-password page as "very ugly" and asked for a UI review, alongside a much larger request for a GLPI/NetBox-style rack visualization (see follow-up entry once scoped/built separately) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-297 | P1 | Historical verified | User reported [[B-296]]'s favorites/recently-viewed fix "doesn't work properly" and asked for real UI testing, not just claims [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-296 | P2 | Historical verified | Two small UX fixes requested together [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-295 | P2 | Historical verified | User had made LDAP fixes on a separate office machine checkout (`dmiltraining85`) they couldn't push from directly, and shared screenshots of the diff/commit ("LDAP optimized") asking that it be replicated here so it could be p… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-294 | P1 | Historical verified | User asked to extend ServiceOps beyond internal ITIL tickets with a Zendesk-style external client/customer support tool, as its own switchable section gated to the "sysops team" -- referencing a screenshot of Zendesk's agent ti… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-293 | P1 | Historical verified | ServiceOps 1.46.0 replaces the flat, category-caption sidebar with a compact GLPI-inspired persistent accordion [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-292 | P2 | Historical verified | Three related requests in one message: (1) the CMDB topology map (`/cmdb/topology`) was "a mess.. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-291 | P2 | Historical verified | Follow-up to [[B-290]]: user asked "make that as same as glpi" for the CI class permission grid [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-290 | P2 | Historical verified | Immediate follow-up to [[B-288]]: user reported "where is that access matrix? i am unable to find the link" -- `/cmdb/permissions` was built, gated, and fully functional, but never actually linked from any page [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-289 | P1 | Historical verified | User shared a screenshot of a real production CMDB search ("bacula") showing the same hostname appearing twice -- once `ci_class=Device`/SNMP-discovered with a real IP, once `ci_class=Server`/no IP, presumably manually imported… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-288 | P2 | Historical verified | User shared 10 screenshots of GLPI (a different ITSM tool used at their employer): a per-asset-type permission matrix (separate Read/Update/Create/Delete checkboxes per role per asset type -- Computers, Network devices, Printer… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-287 | P2 | Historical verified | User sent screenshots from a real scan of an Arista switch: the CI edit page's "Impact analysis" said "Nothing depends on this CI.. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-286 | P2 | Historical verified | User asked whether `app.py` (13,382 lines, every model/route/helper for the whole app in one file) is a stability risk and how to make the app more maintainable, then explicitly asked to start a planned multi-session blueprint … [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-285 | P1 | Historical verified | Two-part user request: (1) "font is different in 'Configuration item/s' compare to other field.. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-284 | P2 | Historical verified | User screenshot from the redeployed change-creation form: with several CIs picked in [[B-283]]'s merged "Configuration item/s" field, the browse (⌕) button rendered as a tall floating vertical strip beside the wrapped chip stac… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-283 | P2 | Historical verified | Immediate follow-up to [[B-282]]: user clarified the ask was not just "let me tick several at once" but "remove Additional configuration items and that feature must be in 'Configuration item/s'" — i.e [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-282 | P2 | Historical verified | User complaint: "the way we add additional CIs.. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-281 | P0 | Historical verified | Discovery review search correctness patch prepared for ServiceOps 1.39.2 [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-280 | P0 | Historical verified | Discovery review UI repair prepared for ServiceOps 1.39.1 [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-279 | P0 | Historical verified | ServiceOps 1.39.0 operational-resilience release [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-278 | P0 | Historical verified | Local login recovery after the port-80 redeployment exposed a pre-existing encryption-key mismatch: the database's three audit-integrity key records (two retired, one active) had been encrypted by a lost prior `SETTINGS_ENCRYPT… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-277 | P0 | Historical verified | ServiceOps 1.38.2 whole-project remediation [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-276 | P2 | Historical verified | User viewed the new `/api/v1/docs` reference page (added in [[B-275]]'s cycle) and reported it stuck on "Loading…" forever [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-275 | P1 | Historical verified | User reported three things together against real hardware: only 6 of 17 known hosts found and "just the IP, need this too to be smart"; a request that after a scan the admin can add selected/add all/skip rather than devices lan… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-274 | P2 | Historical verified | User reported "there are many devices in my network [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-273 | P2 | Historical verified | User reported a real subnet discovery "Run now" appeared to hang forever in the browser (screenshot: the `test` target, `192.168.68.0/24`, stuck on "Never" with the button still showing "Run now" and no feedback) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-272 | P2 | Historical verified | Closed [[B-271]]'s standing "no live SNMP hardware" risk [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-268 | P1 | Historical verified | User reported [[B-267]]'s fix hadn't resolved the underlying problem — clicking anywhere in the "Granted roles" field on the user-edit form (its heading, the info-tip, whitespace between checkboxes) always toggled "requester" s… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-267 | P1 | Historical verified | User-reported bug in the admin user-edit form: clicking the "Calendar integration" dropdown toggled the unrelated "Active" switch instead [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-265 | P2 | Historical verified | Follow-up UX/observability request after live use of [[B-264]]/[[B-263]] and the earlier logging/System Health pass: (1) sign-out was a bare "↗" icon button with no visible text, only an `aria-label`, reported as hard to find; … [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-262 | P1 | Historical verified | LDAP directory synchronization: `serviceops_core/ldap_sync.py::sync_directory` populates already-LDAP-provisioned users' profile fields (title/department/division/employee_id/employee_type), manager reporting chain (`User.manag… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-260 | P2 | Historical verified | Follow-up asked to "make this tool perfect" against the manual-generation tooling landed in [[B-259]], closing the specific gaps that pass's own "not done this pass" note flagged plus the pagination usability gap of a 36-page P… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-259 | P2 | Historical verified | The PDF manual was reported as "too short.. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-258 | P1 | Historical verified | ISO 27001 Annex A-style technical audit plus ITIL governance fidelity check, commissioned to find real gaps before any external certification effort (certification itself requires an accredited auditor and a documented ISMS — r… [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-257 | P2 | Historical verified | Sidebar collapse/scroll felt "jumpy" — user reported clicking the left-nav hamburger caused a shake and the menu snapping back to where it started, describing it like a page refresh [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-256 | P2 | Historical verified | Four more reported gaps from live use of [[B-255]] [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-255 | P2 | Historical verified | Org chart visibility fix, manager-portal performance drill-down, and export controls [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-254 | P1 | Historical verified | Four reported defects from live use of [[B-253]]'s CMDB/demo-data pass [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-252 | P1 | Historical verified | Dedicated `operational_task_detail` page/route for CTASK/PTASK, replacing the inline-table interface. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-251 | P1 | Historical verified | CTASK backfill migration for pre-existing changes; Change Tasks tab redesigned as a table with per-row inline update. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-250 | P0 | Historical verified | `conflict_status` column widened (`VARCHAR(40)`→`VARCHAR(500)`) after a real truncation-triggered 500; ticket-create validation now redisplays the form instead of a generic error page. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-248 | P1 | Historical verified | Identity and administration workspace (searchable user list, admin-only role/active/department control, preferences). [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-247 | P1 | Historical verified | Governed record/list interaction model extended to Change/Problem/enterprise/REQ. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-246 | P0 | Historical verified | PWA service-worker cache-versioning fix (visual delivery bug). [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-245 | P1 | Historical verified | ServiceNow-inspired incident record workspace (dense two-column form, Event history). [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-201 | P0 | Historical verified | Foundation CSRF/session/cookie/deployment release. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-102 | P2 | Historical verified | Explicit isolated test-fixture loader (`tools/load_test_fixture.py`) [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-101 | P2 | Historical verified | Consolidate lifecycle operations behind `./serviceops`. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-042 | P0 | Historical verified | All active IT fulfillment-team members/managers read every INC/CHG; mutation stays owning-team/admin only. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-041 | P1 | Historical verified | Catalog item admin CRUD with governed fields; inactive items fail closed. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-040 | P0 | Historical verified | Object-level authorization across ticket/enterprise lists, direct IDs, dashboards, boards, analytics, searches, attachments, approvals, CI links, REQ/SCTASK creation. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-039 | P0 | Historical verified | Scope REQ/RITM visibility to requested-by/for, fulfillment teams, SCTASK teams, named approvers, admins. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-038 | P1 | Historical verified | Administrator-managed catalog-item fulfillment routing; Laptop/Software default to Windows [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-037 | P1 | Historical verified | Governed related-record network (parent/child INC, INC↔PRB/CHG links, PRB knowledge, RITM↔CHG, PTASK/CTASK). [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-036 | P0 | Historical verified | Append-only in-record task history; material CHG plan changes supersede prior approvals and notify. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-035 | P0 | Historical verified | Explicit owning teams for incidents/requests/changes; only active owning-team members/managers/admins mutate operational fields. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-034 | P0 | Historical verified | Central server-side lifecycle guards prevent approval bypass through any surface. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-023 | P1 | Historical verified | Visual task board and state movement. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-021 | P1 | Historical verified | Unified navigation, search, history, favorites and light-only preferences. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-003 | P0 | Historical verified | Central CSRF enforcement protects every unsafe browser request; rendered forms and JavaScript actions carry session-bound tokens, authentication rotates tokens, and tests prove missing-token rejection and authenticated acceptance. [Evidence](BACKLOG_HISTORY_20261009.md). |
| B-002 | P0 | Historical verified | Production uses an Alembic migration gate with safe fresh-schema creation, existing-schema adoption, version verification, dedicated Kubernetes migration Job and tenant backfill [Evidence](BACKLOG_HISTORY_20261009.md). |

# ServiceOps documentation

This repository is the authoritative source for ServiceOps documentation.
Start here for navigation.

[![CI](https://github.com/awijesundara/serviceops-notes/actions/workflows/ci.yml/badge.svg)](https://github.com/awijesundara/serviceops-notes/actions/workflows/ci.yml)
[![Last commit](https://img.shields.io/github/last-commit/awijesundara/serviceops-notes/main)](https://github.com/awijesundara/serviceops-notes/commits/main)
[![Top language](https://img.shields.io/github/languages/top/awijesundara/serviceops-notes)](https://github.com/awijesundara/serviceops-notes)
[![Code size](https://img.shields.io/github/languages/code-size/awijesundara/serviceops-notes)](https://github.com/awijesundara/serviceops-notes)
[![docs](https://img.shields.io/badge/docs-7%20maintained%20documents-003E4C)](#maintained-documents)
[![for](https://img.shields.io/badge/for-ServiceOps-0C7C68)](https://github.com/awijesundara/ServiceOps)

## Maintained documents

| Document | Read it for |
|---|---|
| [Operations and capabilities](docs/OPERATIONS_MANUAL.md) | User workflows, feature inventory, administration ownership, iOS and AI administration. Source for the public PDF manual. |
| [Engineering and governance](docs/ENGINEERING_REFERENCE.md) | Architecture decisions, ITIL models, UI mapping, controlled blueprints and AI design. |
| [Deployment and recovery](docs/DEPLOYMENT.md) | Installation, identity, upgrades, backup/restore, IPFS, self-hosted inference and release gates. |
| [REST API contract](docs/API_REFERENCE.md) | Authentication, scopes, endpoints, examples and errors. Maintained original of the public API reference. |
| [Privacy and security controls](docs/COMPLIANCE.md) | GDPR records, procedures and templates; ISO 27001 control mappings, policies and assessed gaps. |
| [Current work register](docs/BACKLOG.md) | Deduplicated current statuses, unresolved work and historical verified IDs. |
| [Current implementation plan](docs/IMPLEMENTATION_PLAN.md) | Delivery sequence, dependencies, UI conventions and current acceptance evidence. |

Update these maintained documents directly. The frozen [2026-10-09 history](docs/BACKLOG_HISTORY_20261009.md) retains prior requirements, traceability and dated evidence; do not append current status there. Historical evidence retains its original dates and limitations and does not establish the current state of a running deployment.

## Where to record a change

Update the current implementation plan and work register with implementation and verification evidence. Update the relevant operations,
engineering, deployment, API or compliance section in the same change. Record
architecture decisions in the engineering document and dated acceptance
reports in the current implementation plan. Add sections to these maintained documents rather than
creating another document for each feature or review.

## Sources, assets and public artifacts

- `docs/diagrams/`, `docs/screenshots/` and `docs/readme/` contain image assets;
  their existing paths are preserved for the generated manual.
- `docs/API_REFERENCE.md` is mirrored to the sibling
  `ServiceOps/docs/API_REFERENCE.md`; both copies must be byte-identical.

Internal Markdown sources stay here. The sibling ServiceOps repository retains
its public README, generated `docs/ServiceOps_Complete_Platform_Manual.pdf`,
the public API mirror and README image assets. Local documentation edits do
not authorize commits, pushes, tags, publication or GitHub pipelines.

## Project statistics

| Metric | Value |
|---|---|
| Tracked files | 46 |
| Lines of code (non-blank) | 0 |
| Languages |  |
| Commits | 182 |

CI checks that every relative link and in-document anchor resolves on each push to `main`.

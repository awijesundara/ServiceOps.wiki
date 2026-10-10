# ServiceOps documentation

This wiki is the authoritative source for ServiceOps documentation.
Start here for navigation.

## Maintained documents

| Document | Read it for |
|---|---|
| [Operations and capabilities](Operations-Manual) | User workflows, feature inventory, administration ownership, iOS and AI administration. Source for the public PDF manual. |
| [Engineering and governance](Engineering-Reference) | Architecture decisions, ITIL models, UI mapping, controlled blueprints and AI design. |
| [Deployment and recovery](Deployment-and-Recovery) | Installation, identity, upgrades, backup/restore, IPFS, self-hosted inference and release gates. |
| [REST API contract](REST-API-Reference) | Authentication, scopes, endpoints, examples and errors. Maintained original of the public API reference. |
| [Privacy and security controls](Security-and-Compliance) | GDPR records, procedures and templates; ISO 27001 control mappings, policies and assessed gaps. |
| [Current work register](Backlog) | Deduplicated current statuses, unresolved work and historical verified IDs. |
| [Current implementation plan](Implementation-Plan) | Delivery sequence, dependencies, UI conventions and current acceptance evidence. |

Update these maintained documents directly. The frozen [2026-10-09 history](Backlog-History-2026-10-09) retains prior requirements, traceability and dated evidence; do not append current status there. Historical evidence retains its original dates and limitations and does not establish the current state of a running deployment.

## Where to record a change

Update the current implementation plan and work register with implementation and verification evidence. Update the relevant operations,
engineering, deployment, API or compliance section in the same change. Record
architecture decisions in the engineering document and dated acceptance
reports in the current implementation plan. Add sections to these maintained documents rather than
creating another document for each feature or review.

## Sources, assets and public artifacts

- `docs/diagrams/`, `docs/screenshots/` and `docs/readme/` contain image assets;
  their existing paths are preserved for the generated manual.
- `REST-API-Reference.md` is mirrored to the application repository at
  `ServiceOps/docs/API_REFERENCE.md`; keep the API content synchronized after wiki-link conversion.

Markdown sources and their complete documentation Git history are maintained in this wiki. The ServiceOps application repository retains
its public README, generated `docs/ServiceOps_Complete_Platform_Manual.pdf`,
the public API mirror and README image assets. Local documentation edits do
not authorize commits, pushes, tags, publication or GitHub pipelines.

## Supporting guides

- [Project Overview](Project-Overview)
- [Security Policy](Security-Policy)
- [Database Migrations](Database-Migrations)
- [Monitoring](Monitoring)
- [GitOps Deployment](GitOps-Deployment)
- [Offline Deployment](Offline-Deployment)
- [Artwork Attribution](Artwork-Attribution)

- [Wiki maintenance and migration record](Wiki-Maintenance)
- [Complete platform manual (PDF)](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/ServiceOps_Complete_Platform_Manual.pdf)

# ServiceOps

[Project planning: backlog, timeline, plans, structure, program board, automation and forms](Project-Planning) · [Latest screenshots](Interface-Design-System-2026-10-24) · [Verified release v1.114.0](Release-v1.114.0-2026-10-25).

**Self-hosted IT service management, from request to resolution.**

ServiceOps brings service-desk work, change approvals, configuration records and operational reporting into one application. Run it on your infrastructure with Python, PostgreSQL and Docker or Kubernetes.

[Get started](Deployment-and-Recovery) · [Explore the app](App-Guide) · [REST API](REST-API-Reference) · [Download the manual](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/ServiceOps_Complete_Platform_Manual.pdf)

## See the application

| Your workspace | An incident from start to finish |
|---|---|
| ![ServiceOps dashboard](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/readme/dashboard.png) | ![Incident details and activity](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/readme/incident_detail.png) |
| **Track work and service health.** | **Assign, investigate and resolve incidents.** |

| Employee self-service | Team execution |
|---|---|
| ![Service catalog](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/readme/catalog.png) | ![Task board](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/readme/task_board.png) |
| **Request services through the catalog.** | **Organize fulfillment and operational tasks.** |

## What it covers

| Area | What you can do |
|---|---|
| Service desk | Manage incidents, major incidents, problems, requests, comments and attachments. |
| Service delivery | Publish catalog items, route approvals, fulfill requests and track SLAs. |
| Change governance | Assess risk and affected CIs; obtain manager, owner and CCB approvals. |
| Assets and services | Maintain the CMDB, ownership, service relationships, asset records, suppliers and contracts. |
| Client support and knowledge | Manage client-facing work and mailboxes; publish knowledge for reusable resolutions. |
| Operations | Review analytics, service status, audit evidence and workflow automation; coordinate enterprise operational work. |
| Administration | Configure identity, groups, permissions, integrations and optional AI providers. |

Optional AI supports role-scoped investigations and drafts; write actions remain human-reviewed proposals. REST API and read-only MCP interfaces support integration.

## How a request moves

```mermaid
flowchart LR
    A[Employee request or incident] --> B[Service desk triage]
    B --> C{Approval required?}
    C -->|Yes| D[Manager, owner or CCB review]
    C -->|No| E[Assigned team]
    D --> E
    E --> F[Fulfillment or resolution]
    F --> G[Closure and reporting]
```

## Deployment at a glance

![ServiceOps architecture](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/diagrams/architecture.png)

The web application and workers share PostgreSQL and managed uploads. Identity providers, notifications, NetBox and AI inference are configured integrations. Back up and restore-test the database before upgrades.

## Documentation

| Use it for | Guide |
|---|---|
| Screens and everyday workflows | [App guide](App-Guide), [operations manual](Operations-Manual) |
| Installation, upgrades and recovery | [Deployment and recovery](Deployment-and-Recovery), [offline deployment](Offline-Deployment) |
| Integrations and development | [REST API](REST-API-Reference), [engineering reference](Engineering-Reference), [database migrations](Database-Migrations) |
| Controls and administration | [Security and compliance](Security-and-Compliance), [security policy](Security-Policy) |
| Delivery status and decisions | [Implementation plan](Implementation-Plan), [backlog](Backlog), [dated history](Backlog-History-2026-10-09) |
| Documentation maintenance | [Wiki maintenance](Wiki-Maintenance), [artwork attribution](Artwork-Attribution) |

Screenshots are interface examples; detailed guides retain the requirements and dated verification evidence.

[Latest application review and release QA](Release-QA-2026-10-18).

[Latest security, dependency and release acceptance review](Security-and-Dependency-Review-2026-10-19).

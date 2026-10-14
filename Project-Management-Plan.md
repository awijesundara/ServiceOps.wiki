# Project management plan

Started 2026-10-14. Goal: give ServiceOps the project management capabilities of Jira and ClickUp, built into the same platform as service management, so that delivery work and operational work share people, teams, permissions, search, notifications and reporting.

Backlog entries: B-443 to B-448 (one per phase). Status is tracked in the [backlog](Backlog) and the [implementation plan](Implementation-Plan).

## Principles

1. **A module of its own, connected to ITSM.** Work items are not ITIL tickets: they have project keys (`WEB-123`), per-project workflows, sprints and estimates. They link both ways to incidents, problems and changes. A change can carry its implementation tasks, and a problem can become an engineering bug. Neither Jira nor ClickUp has this built in.
2. **Reuse the platform.** Tenancy, roles, audit, notifications and Web Push, attachments and storage modes, live updates, global search, the REST API (with OpenAPI), the AI assistant, translations and themes all apply unchanged.
3. **Off until enabled.** `PROJECTS_ENABLED` (Administration → Settings) turns the module on per tenant. Existing installations see no change until an administrator enables it.
4. **Each phase is a release.** Every phase ships through the governed release with the full QA used for v1.113.40:
   - full suite;
   - browser smoke and accessibility;
   - stability fuzz on SQLite and PostgreSQL;
   - cross-tenant sweep;
   - a 500-user load check of the new pages.
5. **Built for 500 users.** The target is 100,000 work items per tenant. List, board and backlog queries are measured on that size before release.

## Who can do what

| Role | Access |
|---|---|
| Tenant administrator | Every project; create projects; settings, templates and permission schemes |
| Project administrator | Project settings, members, workflow, fields, sprints and releases |
| Project member | Create and edit work items; comment; log time; manage sprints when allowed by the project |
| Project viewer | Read and comment |
| Everyone else | Projects marked *open to the organisation* can be read; private projects are invisible |

Any active user can be a project member, including users whose ServiceOps role is requester. Project roles are separate from the ITSM roles.

## Feature coverage

The table maps Jira and ClickUp capabilities to the phase that delivers them.

| Capability | Jira | ClickUp | Phase |
|---|---|---|---|
| Projects / spaces, folders, members, private projects | ✓ | ✓ | 1 |
| Work item types: epic, story, task, bug, subtask | ✓ | ✓ | 1 |
| Per-project workflow: statuses, categories, transitions | ✓ | ✓ | 1 (statuses), 3 (transition rules) |
| Priority, labels, assignee, reporter, watchers, start and due dates, estimates | ✓ | ✓ | 1 |
| Multiple assignees | – | ✓ | 1 |
| Comments with @mentions, activity history, attachments | ✓ | ✓ | 1 |
| List view with sort, filter, group and inline edit | ✓ | ✓ | 1 |
| Kanban board, drag and drop, swimlanes, WIP limits | ✓ | ✓ | 1 |
| Work item links: blocks, relates, duplicates, ITSM records | ✓ | ✓ | 1 |
| Backlog ranking, sprints, sprint board, story points | ✓ | ✓ | 2 |
| Velocity, burndown, burnup, sprint report | ✓ | ✓ | 2 |
| Releases / versions, release notes | ✓ | – | 2 |
| Roadmap / timeline (Gantt) with dependencies, milestones | ✓ | ✓ | 2 |
| Custom fields (text, number, select, multi-select, date, user, checkbox, URL) | ✓ | ✓ | 3 |
| Query language and saved filters (`assignee = currentUser() AND status != Done`) | ✓ | ✓ | 3 |
| Calendar, table / spreadsheet and workload views | ✓ | ✓ | 3 |
| Checklists, recurring work, project and work item templates | ✓ | ✓ | 3 |
| Bulk edit and bulk move | ✓ | ✓ | 3 |
| Time tracking: timer, manual logs, timesheets, estimate vs actual | ✓ | ✓ | 3 |
| Intake forms that create work items | ✓ | ✓ | 3 |
| Project docs / wiki pages linked to work items | Confluence | ✓ | 4 |
| Dashboards and widgets; cumulative flow, cycle and lead time | ✓ | ✓ | 4 |
| Goals / OKRs with progress from work items | – | ✓ | 4 |
| Portfolio view across projects | Plans | ✓ | 4 |
| No-code automation rules (trigger, condition, action) | ✓ | ✓ | 5 |
| Git integration (commits, branches, pull requests by key) | ✓ | ✓ | 5 |
| Import from Jira and ClickUp; CSV import and export | ✓ | ✓ | 5 |
| Email to work item; chat notifications (Slack, Teams, Google Chat) | ✓ | ✓ | 5 |
| Fine-grained permission schemes, guest access | ✓ | ✓ | 6 |
| AI: summaries, break an epic into stories, sprint suggestions | ✓ | ✓ | 6 |
| iOS app: my work items, comment, transition | ✓ | ✓ | 6 |

**Deliberately not included**:
- real-time collaborative whiteboards;
- simultaneous multi-cursor document editing;
- in-app chat and video clips.

These are large separate products. The docs in phase 4 are edited by one person at a time, with version history and live "someone else changed this" notices.

## Phases

### Phase 1 — Projects and work items (B-443)

**Status 2026-10-14:** implemented and tested on branch `pm-20261014`; not yet released. See the [backlog](Backlog) entry for the evidence.

**Built beyond the original list:**
- a project overview: progress, open work by person, type and priority, epic progress, overdue items and recent activity;
- board columns that show the first 50 cards, with the rest on the list.

**Deferred to later phases:**
- keyboard drag on the board. Keyboard users change status on the work item page or the list;
- notification preference entries for work item events.

- **Projects:**
  - key, name, description, lead, colour, visibility (private or open to the organisation), archive;
  - members with project roles.
- **Workflow:** statuses per project, each in a category (To do, In progress, Done) with an order. A default workflow is created with each project.
- **Work items:**
  - type, title, description, status, priority, reporter, assignees, watchers, labels;
  - start and due dates, story points, original estimate, parent (epic or parent task), rank;
  - comments with @mentions, history of every change, attachments (using the existing storage modes);
  - links to other work items and to ITSM incidents, problems and changes.
- **Views:**
  - project list;
  - project overview;
  - list view (filter, sort, group, inline status and assignee);
  - board (drag between statuses, swimlanes by assignee or epic, WIP limits);
  - work item page.
- **Platform:**
  - global search;
  - notifications (assigned, mentioned, watched item changed);
  - live board and list updates;
  - audit;
  - REST API (`/api/v1/projects`, `/api/v1/work-items`) in OpenAPI;
  - translations and themes;
  - "My work items" in My work.

### Phase 2 — Agile delivery and planning (B-444)

- Backlog with drag ranking and sprint planning.
- Sprints: goal, dates, start, complete (unfinished items move to the next sprint or the backlog).
- Sprint board, velocity, burndown, burnup and the sprint report.
- Releases (versions) with release notes.
- Roadmap / timeline: bars for epics and items, dependency arrows, milestones, drag to reschedule.

### Phase 3 — Fields, queries, views and time (B-445)

- Custom fields per project and type.
- A query language with saved and shared filters.
- Calendar, table (bulk edit) and workload views.
- Checklists, recurring work and templates.
- Transition rules: required fields, who may move, approval through the existing approval chains.
- Time tracking with a timer and timesheets.
- Intake forms.

### Phase 4 — Docs, dashboards, goals and portfolio (B-446)

- Project docs with version history, linked to work items.
- Configurable dashboards.
- Cumulative flow, cycle time and lead time.
- Goals and OKRs.
- Portfolio view across projects.

### Phase 5 — Automation and integrations (B-447)

- **Automation rules:**
  - triggers: created, transitioned, field changed, scheduled, due soon;
  - conditions;
  - actions: assign, transition, set field, comment, notify, create item, webhook.
- **Git:** GitHub and GitLab webhooks link commits, branches and pull requests by key.
- **Import and export:** importers for Jira and ClickUp exports; CSV import and export.
- **Messaging:** email to work item; chat notifications through the existing integration connections.

### Phase 6 — Enterprise and AI (B-448)

- Permission schemes and guest access.
- AI summaries and breakdowns through the existing AI module.
- iOS work item support.
- A 500-user load evaluation on 100,000 work items.

## Data model (phase 1)

| Table | Purpose |
|---|---|
| `project` | key (unique per tenant), name, description, lead, colour, visibility, next item number, archived |
| `project_member` | project, user, role (admin, member, viewer) |
| `project_status` | project, name, category, position, WIP limit |
| `work_item` | project, number, type, title, description, status, priority, reporter, parent, rank, dates, points, estimate, resolved time |
| `work_item_assignee`, `work_item_watcher`, `work_item_label` | many-to-many |
| `work_item_comment` | threaded comments with @mentions |
| `work_item_history` | field, old value, new value, actor, time |
| `work_item_link` | source, target (work item or ITSM ticket), link type |
| `file_attachment.work_item_id` | attachments through the existing storage |

Every table carries `tenant_id`, and every query is tenant-scoped, as in the rest of ServiceOps.

## Acceptance for each phase

- Each new behaviour has tests that fail without it.
- Browser QA runs at desktop and phone width, with axe (WCAG 2.1 AA, no violations).
- Both themes are checked.
- No cross-tenant or cross-project leaks: private projects are included in the sweep.
- Stability fuzz finds 0 failing routes.
- The 500-user load mix includes the new pages.
- The OpenAPI document is complete.
- Documentation is updated: the user guide, the REST reference, migrations and this page.

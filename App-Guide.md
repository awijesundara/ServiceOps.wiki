# App guide

[Project planning: backlog, timeline, drafts, calendar, goals and team](Project-Planning).

Use the sidebar to move between your workspace, service delivery, operations and administration. The following examples show the main workflows; configuration and permissions determine which screens each person can access.

## 1. Find and organize your work

![Workspace and task board](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/readme/task_board.png)

Review assigned tasks and approvals, then open a record to update its owner, status, notes or attachments.

## 2. Handle incidents and problems

![Incident record](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/screenshots/incident_detail.png)

Record impact and urgency, assign a support team, investigate with related configuration items, and document resolution. Major incidents coordinate service impact; problems capture root cause and prevention.

### Working an incident

- **Work notes and replies.** Below an incident, support teams choose who sees what they write: a **work note** (the default) is for the support teams only; a **reply** goes to the caller. Work notes, their replies and their files are never shown to the caller, in the app or the mobile app, and never notify them.
- **What the caller sees.** The caller sees a plain summary of her incident (status, priority, who handles it, her description) and the replies, not the teams' working form. When the team puts the incident on hold awaiting her, she sees "The support team is waiting for your reply"; replying puts it back in progress.
- **Who hears about it.** A new incident notifies its team; whoever logged it follows it; a caller's reply on an unassigned incident reaches the whole team; incident tasks and reassignments reach every member of the receiving team.
- **Lists.** Incident and change lists open on open work, with one-click views: Open, Assigned to me, My team, Unassigned and All.

- **Caller and Opened by.** Agents logging a call choose the **Caller**, the person with the problem. **Opened by** records who logged it. Requesters are always their own caller.
- **Templates.** Frequent incidents start from a template at the top of the new incident form. Every filled-in field stays editable. Administrators manage templates under **Administration → Incident handling**.
- **Automatic assignment.** Once an administrator has added an active assignment rule, choose **Automatic (assignment rules)** as the assignment group. The first active rule matching the category, subcategory, CI class or service offering picks the team; without a match, the configuration item's support group is used. If nothing applies, the form asks you to choose a team. Rules are ordered and edited under **Administration → Incident handling**, and the incident history names the rule that routed it.
- **Similar incidents.** While you type the short description, open incidents with similar wording appear under the form. **Use as parent** links the new incident to one of them instead of logging the same issue twice.
- **Parent and child incidents.** The **Parent incident** field links an incident to the one it duplicates. A banner at the top of the record shows "Child of INC…" or "Parent of n incidents". When the parent goes on hold, is resolved or closes, its children follow, taking the hold reason and resolution notes. Tick **Also post to all child incidents** to copy a parent's comment to every open child.
- **On hold reasons.** Moving an incident to **Pending** requires a reason: awaiting caller, vendor, change or problem. When the caller replies to an incident awaiting them, it returns to **In Progress** by itself.
- **Incident tasks (ITASK).** Split work for other teams from the **Incident tasks** tab. Each task has a team, an optional due date and a **Required** flag; the incident cannot be resolved while a required task is open.
- **Problem or change from an incident.** **Create → Problem from this incident** raises a problem with the incident's configuration items and links it as the underlying problem. **Create → Change from this incident** opens a change prefilled from the incident and linked to it.
- **Counts at a glance.** The section tabs show how many related records, affected CIs, child incidents, incident tasks and attachments the incident has. **Opened by** also shows how often it was reassigned to another team or reopened.

## 3. Deliver catalog requests

Employees land on their own home page: their open incidents and requests, anything waiting on their reply, and **Get help**, **Request something** and **Find an answer**. When someone has no line manager on file, the line-manager approval is skipped and the fulfilment team still approves; an administrator can make a policy strict again by setting that step's fallback to "Nobody".

![Service catalog](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/screenshots/catalog.png)

Employees select a service. Approval and fulfillment stages organize the request, requested items and service tasks.

- **Approving.** The approval card shows what was asked for (the details the employee typed), and the approver is told the decision was recorded.
- **Fulfilling.** The fulfilment team can close a quick task straight from Open. The request details are on the task page.
- **Keeping the employee informed.** The person a request is for is notified when it is approved, not approved, ready, or closed without being completed.
- **HR and other cases.** When an administrator has chosen an HR team, employees see **Ask HR** on their home page; their cases are listed under **My cases** with the team handling each one.

## 4. Review and approve changes

![Change management](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/screenshots/changes_list.png)

Capture risk, affected CIs, implementation and recovery plans. Required managers, owners and CCB approvers review the change before execution.

![Change approval routing](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/diagrams/change_governance.png)

### Who approves a change

- **Owning team, CI teams and CI owners.** The owning team's manager approves, then the manager of every other team that owns an affected CI, then the **owner of each affected CI**. Each different owner is asked once, however many of the change's CIs they own; when every CI has the same owner, that is one request. The person who raised the change is not asked as an owner.
- **Teams sharing a service or doing a task** approve next, then the CCB and the executive when the change needs board review.
- **Nobody is asked twice.** When the same people already decide an earlier step, a later step folds into it and the step's name lists both; someone who must approve an earlier step is not asked again later.
- **Adding a CI** to a submitted change restarts its approval with that CI's owner included. The earlier round stays visible below the current one.
- **At the same time.** The owning team, CI team and CI owner approvals run in parallel when each names one person, so nobody waits for another. A catalog request's line manager still decides before the fulfilment team.
- **Deciding.** Pending decisions appear first on the approver's home page. Each decision shows the change window, type, risk, impact, CIs and any open incidents, and says whether every approver or any one decides.
- **Open incidents do not block a change.** A change is how an incident gets fixed: open incidents on its CIs are noted on the change for the approvers, and **Create → Change from this incident** names the incident it resolves. Only another change at the same time on the same or a dependent CI is a conflict.

### Reading approval statuses

| Status | Looks like | Meaning |
|---|---|---|
| Requested | amber | Waiting for this person's decision |
| Approved | green | Decided in favour |
| Rejected | red | Decided against |
| Not Requested | dotted outline | A later step, not reached yet |
| No Longer Required, Superseded | grey, italic, dashed outline; the row is italic | Replaced by a newer approval round; it no longer counts |

Cancelled, skipped, withdrawn and retired work uses the same grey, italic style wherever it is listed.

### Data center and change tasks

When a change is cancelled, deleted or rejected, or an incident or problem is closed or cancelled, its unfinished tasks are cancelled with it and leave everyone's work queue; their assignees are notified and the record's history lists them. One rejection ends an approval for everyone still asked.

Task pages list the parent's affected CIs with their rack, site and U position, linked to the rack view, so a data center engineer working a task knows where to go. **My tasks** shows when a change task's window opens; the task can only be worked inside it.

## 5. Connect assets and services

![Configuration management](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/screenshots/cmdb.png)

Track configuration items and asset ownership, understand service relationships, and synchronize supported device information with NetBox.

## 6. Measure service delivery

![Service analytics](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/screenshots/analytics.png)

Review SLA compliance, resolution time, satisfaction and backlog trends. Service status communicates major incidents; audit records retain operational evidence.

## 7. Administer access and integrations

![Administration settings](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/screenshots/admin_settings.png)

Configure users, teams, roles, service settings and integrations. Permission-assignment screens use searchable user additions and explicit removal; saves retain context and show confirmation. Optional AI providers and capabilities are controlled by administrators.

**Workspace teams** (Administration → Workspace teams) choose which team handles each enterprise workspace: HR, security, risk and customer. New records go to that team and its members are notified; the setting can also hand over existing unassigned records. Without a team, records wait unassigned and the form says so.

![Identity architecture](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/diagrams/identity_flow.png)

## 8. Share knowledge and support clients

Only a knowledge article’s author, a manager or an administrator can archive it. Other agents can review and publish an updated version. An active change without its required approval chain cannot advance; it can still be cancelled.

![Knowledge base](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/screenshots/knowledge.png)

Reuse documented solutions and maintain client organizations, contacts and supported mailbox workflows. Managers review team workload and service performance. Browser/PWA and the iOS client provide access to supported workflows. Native ticket views expose linked infrastructure and expandable operational evidence; see [Native ticket details](Native-Ticket-Details).

## 9. Operate and recover

![Backup and upgrade workflow](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/diagrams/backup_upgrade_flow.png)

Use verified backups, migration gates and health checks for upgrades. [Deployment and recovery](Deployment-and-Recovery) covers prerequisites and acceptance checks. [Monitoring](Monitoring) and [GitOps deployment](GitOps-Deployment) describe supporting integrations.

[Full operations manual](Operations-Manual) · [API reference](REST-API-Reference) · [Documentation home](Home)

## Choose your workspace theme

Open **Preferences (gear icon) → General → Theme** and select a card to preview the whole interface immediately. **Reset preview** restores your saved choice. Choose **Save preferences** to keep it across devices; leaving or reloading without saving discards the preview.

Choose Classic Light, Executive Navy, Slate, Forest, Ocean, Indigo, Sandstone, Dark, Graphite or Midnight. **Match system** switches automatically with your device. High contrast, reduced motion and font sizing remain separate preferences. See the [theme and interface review](Theme-and-Interface-Review).

![Live Midnight theme preview, verified in a desktop browser with an isolated test account](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/evidence/20261011-interface-review/midnight-preview-desktop.png)

## Save personal notification choices

Open **Preferences → Notifications** to choose email event types. Turn off email to pause delivery while keeping the saved event choices, then choose **Save notification preferences**. Display preferences use their own **Save preferences** action. Saving keeps you in the category you edited and shows a confirmation. Chat destinations have separate forms, so an unfinished destination does not block an email save.

Use arrow keys, Home and End to move through preference categories. The Forms font-size percentage updates as you move its slider. Wide permission and administration tables can receive keyboard focus and scroll with arrow keys on small screens. [UI review and validation](UI-UX-Review-2026-10-29).

## Attachment deletion

Expand **Delete** beside a ticket attachment, enter a reason (up to 1,000 characters), and confirm deletion. The original comment keeps the filename and an **Attachment deleted** notice; ticket event history records the reason, actor and time. Deleted files cannot be downloaded. Existing deletion permissions and closed-ticket restrictions still apply. Older deletion events without a stored comment link cannot reconstruct a comment notice.

### Complete AI change drafts

Ask for a change and specify the affected system and planned window. **Review and create** opens a draft with the supplied CI, an eligible owning team, planned dates and separate implementation, test and backout plans. Times are interpreted in your profile timezone and shown in UTC on the change form. Missing facts are listed for you to complete; risk stays server-calculated. Review all procedures before submitting: the assistant never creates the change by itself. When a request names several systems (for example "confirm pay-api-01 is healthy, then upgrade pay-api-02"), the draft is attached to the system its title is about; check the configuration item before submitting.

New comments and record events posted through the authenticated iOS app carry an **iOS** badge. It can appear alongside **AI-assisted**. Older activity keeps its existing attribution.

## Projects: nested work and portfolio planning

Open a task, story or bug and use **Subtasks → Add**. Open the new subtask and repeat **Add** to break it down further. Each level retains its own status, assignees, dates, comments and history. Use the ancestor breadcrumb to go back up, or the child list to drill down. Project membership controls editing and board drag-and-drop; read-only boards explain how to request member access. Users without access cannot view a private project.

Clone with **Include subtasks** to copy the entire nested branch. Moving a root task to another project carries all descendants. Deleting an intermediate subtask preserves its children under the next parent; deleting the root promotes direct subtasks to standalone tasks. Invalid cycles and cross-project parents are rejected.

From **Projects → Cross-project planning**, compare progress, date ranges, overdue work and recorded remaining effort across visible projects. Review blocking dependencies and date conflicts. **Schedule preview** shifts displayed project dates without saving changes; **Reset** returns to recorded dates. Remaining effort is not available team capacity, and this baseline does not yet provide persistent Jira-style plans or automatic scheduling.

[Capability inventory and remaining work](Jira-Premium-Assessment) · [Screenshots and verification](Nested-Project-Work-2026-10-17)


## Search project work

Use **Projects → Search work items** to search accessible projects with boolean queries, save private/project-shared filters, favourite them and export access-scoped CSV results. Query sharing does not grant record access. See [supported syntax, examples, sharing and API](Project-Search).


### Backlog and sprints

Open a project → **Backlog and sprints** to create, assign and rank work, run parallel sprints and inspect delivery charts. [Sprint guide](Project-Sprints).


## Mobile dashboards and ticket drill-down

The mobile API now returns personal/team dashboards and each widget's data using the same visibility rules and renderer as the web app. Dashboard counts and chart bars carry a ticket-list reference, so drilling down uses the web list's filters and full record count.

- `GET /api/v1/mobile/dashboards`: visible dashboards and the home dashboard ID.
- `GET /api/v1/mobile/dashboards/{dashboard_id}`: widget data; inaccessible dashboards return 404.
- `GET /api/v1/mobile/ticket-list`: resolve a widget's `kind` and JSON `filter`; cursor pagination includes `meta.total`.

These routes require a mobile user session. Project API access follows the user's existing project permissions; refreshing an older mobile session updates its server-defined scopes. The web OpenAPI document describes the routes. This server support does not by itself prove an installed iOS client renders every widget.

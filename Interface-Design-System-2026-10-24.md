# Central interface design system — 2026-10-24

The previous geometry corrections were runtime overrides layered over page-specific declarations. This change gives shared controls an explicit source and prevents new fixed button dimensions from being introduced independently.

## Ownership

- `design_system/tokens.json`: shared sizing, spacing, type, focus, motion values and density/touch/responsive modes.
- `design_system/components.css`: common controls, frames and reusable stack, cluster, grid, field and panel primitives. Existing class selectors remain compatible.
- `design_system/themes.css`: account theme palettes, generated to the existing static location.
- `tools/build_interface_system.py`: deterministic generation, validation of token names/values/references and stale-output check.
- `templates/_ui.html`: escaped buttons, panels, labelled fields with hint/error slots and employee action cards. Destination authorization stays with callers. Button defaults do not submit forms. Field callers connect hint/error IDs with `aria-describedby`.
- `tools/check_interface_system.py`: disallows newly introduced hard-coded geometry on shared action classes. Initial conflicting declarations were removed; legacy inventory is empty. Specialized board/tree/chart dimensions remain structural page concerns. This guard currently covers shared button geometry, not every possible CSS declaration.

The protected component reference is under Administration → Platform & security → Interface standards and global menu search. It demonstrates real shared components with clearly labelled sample data. Employee Home uses the shared action-card macro. The generated stylesheet supplies the common contract to existing pages without rewriting their business forms.

## Validation

Four browser runs cover 14 routes each (56 page/layout combinations): desktop light, compact dark, phone touch and tablet dark touch. Checks measure action heights, field alignment, frame edges, integrated multi-CI sizing, hidden panels, horizontal overflow, JavaScript errors and axe accessibility violations. The reference page is included. Screenshots use synthetic local test records; they are not production data.

Thirty functional checks passed for the design-system contract, authorization, service notices, service creation and approval UI. The focused contract suite subsequently passed four checks after retiring conflicting page styles. Generator currentness, dark generation, Ruff and whitespace checks passed.

Eleven existing project/control/filter browser scenarios also passed after the shared button overrides were retired. Source assertions and generated-output checks run in pytest; the guard is not a claim that every possible page style has been migrated.

## Local MicroK8s acceptance

Accepted as Helm **252**, image digest `sha256:6564bf7ef09774470f1fe35bbff543e9e01e6776fc47a78cf9aa40e7d2d6efbf`. Pre-upgrade backup `serviceops-20261024T132456Z.dump` restored successfully with 183 tables, 489 tickets, 50 work items, four projects and schema `20261023_0143`. All four deployments are ready; health/readiness return 200, the retained Helm test succeeded, and public Cloudflare Access returns 302. Helm remains deployed after the test. No release metadata repair was needed.

All five runtime container logs (web, static edge, outbox, AI and events) contain no ERROR/CRITICAL/traceback entries. Existing API-token-pepper fallback configuration warning remains; no credentials or security settings changed. Six bound PVC identities and role/group assignment hashes are unchanged. 21 unique runtime source hashes match the workspace, and four served CSS files match on-disk bytes. Live read-only Home/status rendering passed for requester, agent, manager and admin; the new reference renders for admin. Public authenticated browser SSO was not repeated.

[Machine-readable acceptance](docs/evidence/20261024-interface-design-system/acceptance.json). Component-reference screenshots use synthetic local data: [desktop light](docs/evidence/20261024-interface-design-system/admin-interface-standards-1440-light.png), [compact dark](docs/evidence/20261024-interface-design-system/admin-interface-standards-1280-dark.png), [phone](docs/evidence/20261024-interface-design-system/admin-interface-standards-390-light.png), [tablet dark](docs/evidence/20261024-interface-design-system/admin-interface-standards-768-dark.png).

# Wiki maintenance

The ServiceOps wiki is the canonical documentation source. Update the relevant operations, engineering, deployment, API or compliance page alongside the current implementation plan and backlog. Keep historical requirements and evidence dated; historical success does not establish current deployment status.

## Editing locally

```bash
git clone git@github.com:awijesundara/ServiceOps.wiki.git
cd ServiceOps.wiki
python3 tools/check_wiki_links.py
```

Pages live at the root with readable names. Images and validation evidence retain their paths under `docs/`. The public REST API mirror and generated PDF remain in the application repository. Documentation generation scripts and their dependencies are retained here; set `SERVICEOPS_REPO` when the application checkout is elsewhere. Wiki pushes do not execute GitHub Actions, so run the link checker before publication.

## Migration record

Migrated on 2026-10-10 from serviceops-notes, preserving its main-branch Git history, all maintained pages, frozen backlog history, image assets, raw validation evidence, and current uncommitted deployment status updates. Related application guides, the platform PDF, and local documentation-generation tooling are included. Private agent instructions, credentials, environments, caches and editor artifacts are excluded.

The source repository will be deleted only after the published wiki has been independently cloned and its pages, links, assets and history verified. A local Git bundle of the original source repository is retained for recovery. The migration manifest records source and destination checksums.

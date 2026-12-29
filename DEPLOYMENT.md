# Deployment

ekgf.org is served by GitHub Pages. This repository holds the sources;
it does not deploy anything itself.

## How the site is published

1. `EKGF/ekgf.github.io` runs its `Pages` workflow.
2. It checks out this repository's `main` and builds the apex with
   GraphArch (`grapharch build`, which finds `.grapharch/grapharch.ttl`).
3. It adds its own root files (`robots.txt`, `favicon.ico`, the Google
   Search Console verification file), runs
   `scripts/test_apex_preview.py` against the output, and deploys to
   GitHub Pages.
4. The custom domain `ekgf.org` is configured on that repository's
   Pages settings. Project sites such as `/dprod/` and `/grapharch/`
   are served from their own repositories under the same domain.

## Triggers

- Daily schedule (05:17 UTC) in `EKGF/ekgf.github.io`.
- `repository_dispatch` of type `ekgf-website-main`, sent by
  `.github/workflows/apex-pages.yml` here when `publication/**`,
  `.grapharch/**` or `scripts/test_apex_preview.py` change on `main`.
  This needs the optional secret `EKGF_APEX_DISPATCH_TOKEN` (a token
  allowed to dispatch events on `EKGF/ekgf.github.io`). Without it the
  workflow warns and the change is picked up by the daily schedule.
- Manual: run the `Pages` workflow in `EKGF/ekgf.github.io` with
  `workflow_dispatch`.

## Files the publisher depends on

Keep these paths stable: `publication/`, `.grapharch/grapharch.ttl` and
`scripts/test_apex_preview.py`.

## CI in this repository

- `CI` builds the apex preview and checks it, and validates commit
  messages on pull requests.
- `GraphArch` publishes the repository documentation page and checks
  its Pages caller.

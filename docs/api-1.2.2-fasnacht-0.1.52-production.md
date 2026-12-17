# Production promotion: API 1.2.2 and FasnachtsPage 0.1.52

Deployed on 2026-11-16 using the exact home-accepted immutable images, without rebuilding. API includes oldaplib 1.2.1. Production API is https://api.oldap.org; the frontend is https://fasnacht.digital.

Only API, its coupled identity consumer and FasnachtsPage were replaced. Jena, Redis, Caddy, oldap-app and SALSAH retained their container IDs. No ontology/data migration, media deployment, batch job or business-data write was performed.

## Acceptance

Routine-updater tests (20), immutable-image preflight, activation/readiness and final partial no-change plan pass. API health reports v1.2.2 and reachable Jena. The frontend renders v0.1.52. Desktop/mobile public pages and actual authenticated archive filters, selection, placement preview, destination selection and nested-dialog ordering pass with no JavaScript errors or content writes. Public/authenticated API checks match placement totals for 20 direct media and three entries, including a 255-medium album (~0.18–0.21 seconds). These are single samples, not load-test percentiles. Authenticated schema:description history returns 200; its sampled record has no snapshots. Restoration writes were not exercised on production.

## Selection and recovery

Use `releases/production-20261116.json` for this two-component selection. `releases/current.json` includes the same API/frontend references. Its stale harvester references were also reconciled to the already-installed standard/OCR refs from production-1.1.0; this was local bookkeeping only, with no batch deployment. All other selection entries remain unchanged.

Private Compose backup: `/opt/oldap/compose/routine-update-20261115T230927587875Z`.
Rollback is `releases/production-20261116-rollback.json`, selecting only the previous API 1.2.1 and frontend 0.1.51 images. Run `make plan-vm` then `make deploy-vm` from oldap-setup with an absolute `RELEASE_FILE` pointing to that rollback file and the established protected become arguments. Retain database/history contents; no database restore is involved. The updater coordinates batch/recovery locks and restores configuration/consumers if activation fails.

Exact references and sanitized results: [receipt](api-1.2.2-fasnacht-0.1.52-production-results.json). Private logs: `/Users/rosenth/Library/Application Support/OLDAP/releases/20261116-api-1.2.2-fasnacht-0.1.52-production`.

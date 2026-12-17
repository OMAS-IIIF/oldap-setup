# Production patch deployment 1.2.1

Promoted the exact home-accepted immutable API/tools image references to oldap.org
on 2026-11-15 through the shared image-only updater, with existing batch-maintenance
and namespace-recovery coordination. Running API/library report 1.2.1.

Only API and identity containers changed. Jena 1.1.0, Redis, Caddy and the three
frontends retained their container IDs. No ontology or business-data migration
was required. No tools service is installed in production; the release pins its
1.2.1 image without provisioning or starting jobs. Media and batch services were
not deployed.

Public health/status, app and Fasnacht return 200. Health reports Jena reachable
and v1.2.1. Anonymous-token authentication and MediaObject search pass (three
records). Unauthenticated model access returns 401. Final explicit production
plan reports no pending changes. No business-data writes were used for acceptance.

`releases/production-1.2.1.json` retains the promoted selection. Only API/tools
entries in `releases/current.json` were updated; all other selections are preserved.
Home acceptance and release tests are documented in `patch-home-1.2.1.md` and
`../../oldaplib/docs/release-1.2.1.md`.

## Recovery

Private configuration backup: `/opt/oldap/compose/routine-update-20261114T232952198888Z`.
Previous selection: `releases/production-1.2.0.json`. Use the shared updater and
coordination procedure in `routine-production-updates.md` for image rollback;
retain database and annotation/history contents.

[Exact digests and acceptance receipt](patch-production-1.2.1-results.json).

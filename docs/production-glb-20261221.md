# Static GLB on Production, 2026-12-21

The [application pins](../releases/production-glb-20261221.json) select AMD64
images for Production. The API and identity use the installed 1.2.21 baseline
with the staging IRI fix and oldaplib 1.2.16 model3d return support. The UI
uses 7811505 (0.1.72) plus the GLB changes. Package versions remain unchanged.
Use digests to identify these releases. The Home application pins target
older versions and must not be used for Production.

The controller retains the source snapshots, test scripts and receipts in
`~/Library/Application Support/OLDAP/releases/20261221-production-glb/`.
The separate media image is
`lrosenth/oldap-mediahelper@sha256:6de25ba703f7670fc81d2b172215ced59cb74aa42dbe70a7815fd5fb0a1c12bb`.
See `oldap-mediaserver/docs/glb-validation.md` in the workspace for the
worker drain, Caddy changes and media recovery files.

## Activation and rollback

Verify the complete Jena 1.2.16 manifest with `make plan-release-vm`.
Use the [routine workflow](routine-production-updates.md) with scoped
release files. Replace the media services first with the existing API
available for drain. Next update API and identity together, then the
frontend. Check anonymous reads before enabling GLB uploads.
The API selection backup is
`/opt/oldap/compose/routine-update-20261221T003038249562Z`.

The controller's `gate.py` runs as an Ansible script with Python 3 and
become on dhlab-oldap only. Supply `plan` then `enable` in separate calls,
each followed by the installed frontend repository and digest as one
argument. It checks maintenance and recovery locks and permits only
PUBLIC_GLB_UPLOADS_ENABLED=true on fasnachts-page through
`glb-production-compose.yml`.

To disable new UI selections run the same script with `disable` and the
installed frontend pin, then reload clients. This preserves reads and does
not disable direct API traffic. Before reverting images, verify no later
changes would be lost and that existing models retain compatible readers.
Review the [rollback pins](../releases/production-glb-20261221-rollback.json)
with plan-vm before deploy-vm. Preserve stored data and all other overlays.

## Verification

- The initial anonymous archive had 1,397 results. The service manifest
  matched and the initial plan reported no image drift.
- Passed 34 API tests plus 14 subtests in the isolated image, 277 frontend
  tests, targeted lint (separate project inclusion for the viewer fixture),
  production build and 22 setup tests. The frontend type check retains its
  existing 22 errors and 30 warnings.
- Chromium verified the AMD64 image with simulated archive and editorial
  data. The live archive increased to 1,398 results with a single 3D hit.
  Desktop and touch-emulated Chromium verified filter, lazy load, rendering,
  back navigation, rotation and pinch over the real HTTPS origins. The
  anonymous admin refresh returned 401 as before the change.
- Eight API, upload and asset preflights and 24 signed/unsigned GET, HEAD
  and range checks passed. Only https://fasnacht.digital received CORS
  permission among the tested origins. Invalid grants returned 403.
  GLB and original matched the fixture bytes and both JPEG previews loaded.
- After withdrawal anonymous lookup, GLB, original and previews returned
  404 while the editor could still read the file. Guarded disposal reported
  no cleanup pending. Both the crystal and its provider were removed and
  confirmed absent for both readers. The public archive returned to 1,397
  results and zero 3D hits. No roles, permissions or ontology were changed.
- The frontend backup is `/opt/oldap/compose/routine-update-20261221T003349781654Z`.
  The gate backup is `/opt/oldap/compose/glb-gate-g9c4zj3i/.env`.
  The served upload flag is true. Both health checks passed and the repeat
  release plan verified all selectors and the unchanged Jena distribution.

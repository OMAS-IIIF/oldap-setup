# Production published media assignment, 2026-12-22

This [scoped selection](../releases/production-link-20261222.json) extends the
[SPZ release](production-spz-20261221.md). API and Jena identity use the
same API 1.2.21 image with the two publication routes and oldaplib 1.2.16
self-link guard. FasnachtsPage 0.1.72 includes the matching client and
relationship editor. Distinguish builds by image digest. Retain controller
evidence under
`~/Library/Application Support/OLDAP/releases/20261222-production-link/`.

## Recovery

Check the full Production release for drift, including Jena 1.2.16. Follow the
[routine update workflow](routine-production-updates.md) with the
[previous selection](../releases/production-link-20261222-rollback.json) as
an absolute `RELEASE_FILE` for `make plan-vm` and `make deploy-vm`. Verify
API and public archive health, login and delivery. Preserve archive data
and both model upload overlays. Changing the application images does not
remove any saved relationships.

## Acceptance

- The full plans matched seven configured pins and Jena 1.2.16 before and
  after deployment. Only oldap-jena-identity, oldap-api and fasnachts-page
  restarted. The deployment backup is
  `/opt/oldap/compose/routine-update-20261221T232312465823Z`.
- 100 API/library tests and 49 subtests, 201 frontend tests, targeted lint,
  build, four AMD64 browser checks and 36 setup tests passed. Existing Svelte
  check baseline of 22 errors and 30 warnings. Admin UI tests used fixtures.
  Production writes used the authenticated HTTPS API. Both new endpoints
  passed CORS preflight for fasnacht.digital and denied a lookalike origin.
- The synthetic SPZ was initially private. After standalone publication the
  API rejected a draft parent and an anonymous review. Adding the published
  parent preserved the asset ID, grants, status and pre-existing metadata.
  Five anonymous GETs during apply each returned HTTP 200 with identical
  16,291-byte models. An exact retry returned the same receipt.
- Public Chrome tests showed one additional 3D hit before and after linking.
  Its destination changed from the medium to the object. The original medium
  URL still opened the viewer. Both desktop and emulated 390 × 844 touch
  passed on-demand activation, rendering, orbit, zoom, reset and navigation.
- The parent blocked staging return as expected. An authenticated one-off
  transaction under the application writer gate checked the publication-link
  receipt, exact pair, permissions, references, post-link revision, asset ID,
  filename and checksum. It removed only the synthetic relation, first with
  forced rollback and a read check, then with commit. There is no new unlink
  endpoint. Audit receipts remain.
- Reviewed return to the existing BMG top folder restored private access.
  The guarded discard matched the resource and asset identifiers and reported
  no pending cleanup. The asset directory, record, test object and provider
  were absent. Both public browser sizes returned to 1,402 hits and the same
  five GLBs. The digest of their projected identifiers, names, asset IDs and
  parent references matched the baseline.

# Production archive media fields 0.1.74, 2026-12-24

The [scoped selection](../releases/production-fields-20261224.json) updates
FasnachtsPage only. The AMD64 image uses the checksum-verified
[Production 0.1.73 source](production-editor-20261223.md) with the runtime
delta from FasnachtsPage commit `f4754916359e502cfc9dac6eeb2e6c55337a36ca`.
Tracked source files, assets, messages and package manifests matched the
pushed checkout. The protected controller directory
`~/Library/Application Support/OLDAP/releases/20261224-production-fields/`
holds build inputs, checksums, test results and release receipts.

## Recovery

Check the complete plan with make plan-release-vm. Use the absolute
[rollback selection](../releases/production-fields-20261224-rollback.json)
as RELEASE_FILE for make plan-vm and make deploy-vm following the
[routine update workflow](routine-production-updates.md). Verify the
complete plan and archive UI again. Image rollback preserves saved data.

## Verification

All 394 frontend tests and 45 deployment tests passed. Chrome exercised
position editing across six formats and verified the AMD64 image's GLB
and SPZ workflows, previews, gallery and public navigation.

Only fasnachts-page restarted. Compose backup
`/opt/oldap/compose/routine-update-20261223T232023621495Z` is on Production.
The full plan confirmed Jena 1.2.16 unchanged and all installed images
at the expected digests. The optional tools service remained absent.

A private synthetic SPZ upload from the object editor returned HTTP 200.
The checksum, inherited title, single link, practice, grouping, represented
object and event types, organisation and role matched the submitted values.
Only `schema:position` changed from 2 to 7. Chrome and the API confirmed
the saved record after reopening. Anonymous original and derivative reads
returned HTTP 404. Public Chrome checks at desktop and mobile sizes found
1,402 records and five model cards. The mobile check waited for the cards
after the result count changed.

Reviewed return and staging discard completed without pending cleanup.
The test medium, parent and provider returned authenticated HTTP 404.
Anonymous requests for both asset URLs also returned HTTP 404.

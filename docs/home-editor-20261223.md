# Home archive editor 0.1.73, 2026-12-23

The [Home selection](../releases/home-editor-20261223.json) replaces only
FasnachtsPage. The AMD64 build uses the verified [Home link](home-link-20261222.md)
snapshot and the frontend source delta from FasnachtsPage commit
`10ec41efa1665500b69403b3020a82343e92dc10`. The four modified source files
matched their pre-change Git versions. The new shared field component and the
0.1.73 package manifests are included. This preserves Home's archive search
and schema differences. Do not use this image for Production.

The protected controller directory
`~/Library/Application Support/OLDAP/releases/20261222-home-editor/` holds the
build context, checksums, patch, test logs and deployment receipts. The
[previous pin](../releases/home-editor-20261223-rollback.json) restores the
prior frontend. Check the full plan before and after, then use the
[routine workflow](routine-production-updates.md) with the absolute rollback
file as RELEASE_FILE for plan-home and deploy-home. Image rollback does not
reverse publications or metadata edits.

## Verification

Only fasnachts-page restarted. The full plan confirmed Jena 1.2.9 and all
seven selections. The rollback backup is
`/opt/oldap/compose/routine-update-20261222T230757572862Z`.

The Home source passed 32 targeted tests and isolated Chrome publication
and history checks. Svelte check reported 22 existing errors and 27 warnings.
The AMD64 image passed GLB/SPZ admin and public browser checks. All 36
Jena update tests passed.

Chrome used a temporary Home session and the deployed media editor from
the media list. Cancelling the real publication review kept the synthetic
SPZ private. The next preview and committed receipt covered exactly the
one test medium. Reopening confirmed publication and the status lock.
Anonymous desktop and emulated touch browsers found the model and verified
SPZ delivery, CORS, rotation, zoom, reset and back navigation.

The unchanged object-list preview query for 35 records encountered a Jena
HTTP 413 response wrapped as API HTTP 400. This optional thumbnail lookup
is separate from the media editor. The list remained usable.

Reviewed return restored private delivery. The original DELETE grant was
restored only on the synthetic staging record before guarded discard.
The medium and temporary provider were absent on authenticated reads.
Original and derived assets returned 404 anonymously. Both public browsers
again reported 376 results and no 3D models.

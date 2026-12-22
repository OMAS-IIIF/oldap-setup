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

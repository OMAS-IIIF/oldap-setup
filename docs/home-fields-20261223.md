# Home archive media fields 0.1.74, 2026-12-23

The [scoped selection](../releases/home-fields-20261223.json) changes only
FasnachtsPage. The build uses the [verified Home snapshot](home-previews-20261223.md)
plus the runtime delta from FasnachtsPage commit
`f4754916359e502cfc9dac6eeb2e6c55337a36ca`. All four changed source files
and both package manifests matched Git before and after applying the patch.
This retains Home's existing search and schema differences. Use a separate
build for Production.

The protected controller directory
`~/Library/Application Support/OLDAP/releases/20261223-home-fields/`
contains the Home build context (`home-web`), checksums, patch, image
receipts and test logs. The Home sources passed 29 targeted tests and
Chrome editor regressions for all six media formats.

## Recovery

Check the complete release plan before and after the change. Use the
[previous image pin](../releases/home-fields-20261223-rollback.json) as
an absolute RELEASE_FILE for make plan-home and make deploy-home following
the [routine update workflow](routine-production-updates.md). Recheck
the archive UI. Reverting the image preserves saved metadata.

# Production archive editor and previews, 2026-12-23

The [scoped release](../releases/production-editor-20261223.json) selects
FasnachtsPage 0.1.73 from commit `92e7c13e8bfdab88bb4e4c2a4d59aa1f3c2e8d33`.
The controller applied the Git delta to the verified [0.1.72 image sources](production-link-20261222.md)
and compared the resulting runtime sources and package manifests against
the pushed checkout before building for AMD64. Keep the build inputs,
checksums and private receipts under
`~/Library/Application Support/OLDAP/releases/20261223-production-editor/`.

## Recovery

Inspect the full release for drift. Use the [previous frontend pin](../releases/production-editor-20261223-rollback.json)
as an absolute RELEASE_FILE for make plan-vm and make deploy-vm following
the [routine update workflow](routine-production-updates.md). Recheck
the complete plan and browser access. Image rollback preserves metadata,
publication state and thumbnails.

## PDF previews

The asset record for `1907-1908_bmg-protokolle.pdf` matched the storage
location. Neither JPEG existed. The installed mediahelper rendered page
one and installed only the two missing images without overwriting files.
Authenticated Chrome retrieved both JPEGs with HTTP 200 and verified the
128 and 256 pixel dimensions and checksums. The original and document.pdf
retained SHA-256 `2022cd747ee3bce3cff6190f92419743df1fd71933e5193fc2329ea66bbd7d94`.

## Acceptance

Only fasnachts-page restarted. The full post-deployment plan showed no
drift. The Compose backup is at
`/opt/oldap/compose/routine-update-20261222T233050542969Z`.

Chrome verified all 43 entries across both admin list pages. The previous
35-target query returned HTTP 400 on Production. Batches of at most ten
returned HTTP 200 and all 36 displayed thumbnails decoded. The Protokolle
search displayed the restored preview and both JPEG checks passed again.

Cancelling publication kept the synthetic SPZ private. Confirmation applied
only to that resource. Reopening the editor verified the published status
and lock. Desktop and touch-emulated Chrome found six 3D results during
the test and verified on-demand loading, CORS, rotation, zoom and reset.

After returning the fixture to private access and discarding it, the
medium, temporary provider, original and derivative returned HTTP 404.
Both browser profiles again reported 1,402 results including five 3D entries.

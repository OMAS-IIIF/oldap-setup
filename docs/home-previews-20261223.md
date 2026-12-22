# Home archive previews, 2026-12-23

The [Home frontend pin](../releases/home-previews-20261223.json) applies
the admin route delta to the [Home 0.1.73 editor](home-editor-20261223.md).
The protected controller directory
`~/Library/Application Support/OLDAP/releases/20261223-home-previews/`
contains the verified source, previews.patch, image checks and receipts.
Only fasnachts-page restarted. The complete post-deployment plan matched
Jena and all seven selections.

The previous 35-target request returned HTTP 400 with Jena HTTP 413, even
with LIMIT 10. Ten targets returned 294 records with LIMIT 5000. The new
first page uses 10, 10, 10 and 5 targets. Page two uses two. All nine
requests for pages 1, 2 and 1 returned 200 in authenticated Chrome.
34 of 37 entries displayed images. Two had no selected preview.
Both JPEG sizes for 1907-1908_bmg-protokolle.pdf returned HTTP 404
from the media server, independently of search. No data was modified.

For rollback, verify the full plan and use the [prior pin](../releases/home-previews-20261223-rollback.json)
as an absolute RELEASE_FILE with make plan-home and make deploy-home.
Check the full plan and archive UI again. Backup directory on Home:
`/opt/oldap/compose/routine-update-20261222T231738258941Z`.

## Home PDF thumbnail repair, 2026-12-23

The Home media directory for asset `-Cv5LMPHqRhr` contained the original
and document.pdf but neither thumbnail. The installed PDF renderer generated
thumb128.jpg and thumb256.jpg from page one. Both were installed without
overwriting files. SHA-256 of both PDFs before and after was
`2022cd747ee3bce3cff6190f92419743df1fd71933e5193fc2329ea66bbd7d94`.
Authenticated Chrome decoded the Protokolle preview in the object list.
Both JPEG requests returned HTTP 200 with matching dimensions and checksums.
All 34 selected thumbnails on page one decoded successfully.

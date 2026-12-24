# Home media server URLs, 2026-12-24

The [Home API image](../releases/home-serverurl-20261224.json) extends the
[position repair](home-position-20261224.md) with typed ZIP imports.
API 1.2.16 and oldaplib 1.2.14 keep their package versions. The digest
identifies the patch. New staging media use xsd:anyURI for shared:serverUrl.
The import checks required literals on its new folders and media in the
same Jena transaction before marking the job imported.

For image recovery, use the absolute path of the [previous API selection](../releases/home-serverurl-20261224-rollback.json)
as RELEASE_FILE for make plan-home and make deploy-home following the
[Home procedure](home-service-release.md). Verify all pins before and after.
Rolling back the image preserves corrected data but reintroduces untyped
ZIP imports.

## Data procedure

Run [normalize_archive_positions.py](../scripts/normalize_archive_positions.py)
with `--server-urls` inside the Home API container using its existing environment.
Keep this flag for every step. Omitting it selects positions. Save the JSON
line including its newline privately and review the inventory and SHA-256.
Use `--rehearse SHA256` and check that the next export matches byte for byte.
Use `--apply SHA256` with the original digest only after a clean rehearsal.
The transaction checks the schema and inventory under the writer lock,
rejects ambiguous or annotated legacy values and retypes only xsd:string
server URLs in the Fasnacht staging, archive and library media classes.
Verify all values after commit. Inspect uncertain commits before retrying.
Never restore the backup over newer edits.

Protected build files, exports and receipts reside on the controller in
`~/Library/Application Support/OLDAP/releases/20261224-home-serverurl/`.

## Verification

- All seven service pins matched after restarting oldap-api and
  oldap-jena-identity. Jena was unchanged. Compose backup
  `/opt/oldap/compose/routine-update-20261224T000353585977Z`.
- 68 isolated import tests and 54 setup tests passed. On Home the
  installed serializer and transaction query accepted synthetic IIIF and
  PDF media and detected missing, conflicting and mistyped literals.
  A separate query confirmed the temporary graph was absent after abort.
  This exercised the persistence layer without uploading a ZIP.
- Rehearsal restored the byte-identical export. Retyping affected 129
  staging and three archive records. All 655 URL strings and the checksum
  of 13,601 other outgoing statements matched. All 319 positions were
  unchanged. A second rehearsal found zero conversions.
- Public archive search in Chrome returned 376 results.

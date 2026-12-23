# Home media position repair, 2026-12-24

A position stored as `xsd:int` reads as the schema's `xsd:integer` in
OLDAP. Matching the latter as a literal in a DELETE/INSERT WHERE misses the
original triple. The previous timestamp-only check reported success even
though the position did not change.

The [Home API selection](../releases/home-position-20261224.json) applies
the oldaplib resource update check to the [Home link image](home-link-20261222.md).
API 1.2.16 and library 1.2.14 package labels remain unchanged. The digest
identifies the patched image. Use the [previous image](../releases/home-position-20261224-rollback.json)
as absolute RELEASE_FILE for make plan-home and make deploy-home under
the [routine update procedure](routine-production-updates.md) if necessary.
Verify the full plan before and after. An image rollback preserves the
data correction but loses the new check.

## Data procedure

Use [normalize_archive_positions.py](../scripts/normalize_archive_positions.py)
inside the selected Home API container with its existing environment and
standard Jena transaction access. Run without arguments first. Save only
the resulting JSON line (including the trailing newline) in a private file
on the controller. Review the full position inventory and its SHA-256.
Never check this backup into Git.

Pass the reviewed digest to `--rehearse` to verify all conversions and
abort. Compare a fresh export to the original. Then use `--apply` with
the same digest. Both paths check the schema, reject ambiguous positions
and reified assertions, and require the same preimage under the writer
lock. Only the datatype of legacy media positions in the Fasnacht data
graph changes. The lexical forms, current metadata, grants, timestamps
and history are left alone. Recheck the export after commit. On uncertain
commit, inspect the transaction and current inventory before any retry.
Do not restore stale values over subsequent edits.

Protected receipts, the Home patch, before/after exports and checksums
are in the controller's `~/Library/Application Support/OLDAP/releases/20261224-home-position/`.

## Home verification

The full deployment plan matched Jena 1.2.9 and all seven image pins.
Only oldap-api and oldap-jena-identity restarted. The Compose backup is
`/opt/oldap/compose/routine-update-20261223T234151476238Z`.

- A private synthetic SPZ reproduced the legacy failure. Setting 2 to 7
  returned 200 but only the modification timestamp changed.
- With the new image, both a position update and a combined title and
  position update returned 409. The complete API record, timestamp and
  both histories were unchanged.
- Rehearsal rolled back to a byte-identical inventory. The committed
  conversion affected 314 existing positions plus one synthetic position.
  All 320 values matched the backup, including five already canonical
  positions. Gluggsi retained 0 and its 23 other outgoing statements
  matched their pre-migration checksum.
- After normalization the API set the fixture to 0, then Chrome changed
  it to 7. Reopening confirmed all six content fields and position 7.
  The first edit test filtered an unrelated placement-status read. The
  subsequent read ran normally. Public search still returned 376 entries.
- The private fixture, parent, provider and two asset URLs returned 404
  after cleanup. A final comparison confirmed all 319 original numeric
  values and an idempotent rehearsal reported zero remaining changes.

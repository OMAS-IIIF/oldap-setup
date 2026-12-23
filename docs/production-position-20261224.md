# Production archive position repair, 2026-12-24

The [scoped selection](../releases/production-position-20261224.json)
applies the checked update in oldaplib commit
`dadbcfb6ea9989a83ef21f868110e89b1cc1de12` to the previous Production
API image. Only objectfactory.py differs. The API 1.2.21 and oldaplib
1.2.16 package labels remain unchanged. Identify the build by digest.

## Safeguards

The [data procedure](home-position-20261224.md#data-procedure) runs
inside the selected Production API container. Compare the pre-test
inventory to the writer-locked review, allowing only the private
fixture with canonical position 2. Require precisely 314 legacy terms
and verify every lexical value and datatype independently after commit.
Protected exports, image receipts and test logs are under
`~/Library/Application Support/OLDAP/releases/20261224-production-position/`.

## Recovery

Check make plan-release-vm before and after applying the
[previous API image](../releases/production-position-20261224-rollback.json)
as an absolute RELEASE_FILE for make plan-vm and make deploy-vm per the
[routine workflow](routine-production-updates.md). Image rollback drops
the extra write checks and preserves corrected RDF. For data recovery,
review the per-resource inventory against current values to avoid
overwriting later edits. Never replay a commit of unknown outcome.

## Verification

The candidate passed 147 isolated tests and 49 subtests. The routine
update restarted only oldap-api and oldap-jena-identity. The full plan
verified Jena 1.2.16 and the installed digests. The optional tools service
remained absent. The Compose backup is
`/opt/oldap/compose/routine-update-20261223T234658784076Z`.

- A private synthetic SPZ with a deliberately mismatched integer type
  rejected both a position-only edit and a mixed title and position edit
  with HTTP 409. The full record, timestamp and histories were unchanged.
- The fixture was returned to canonical position 2 separately. Rehearsal
  rolled back to a byte-identical inventory. The committed normalization
  changed exactly 314 datatypes. All 322 original values matched the
  pre-test backup. Gluggsi retained 0. Its 28 other outgoing statements
  matched their previous checksum. The exact integer lookup now matches
  one assertion and the legacy lookup matches none.
- Desktop and touch-emulated Chrome reported 1,402 public archive records
  and five 3D cards. The private fixture remained absent.
- After migration the API set the fixture to 0, then Chrome saved 7.
  Reopening confirmed position 7 and all six content fields. No other
  fields except the modification timestamp changed. The medium, parent,
  provider and both asset URLs returned 404 after cleanup. A final
  comparison verified the 322 original values and a repeat rehearsal
  found zero remaining conversions.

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

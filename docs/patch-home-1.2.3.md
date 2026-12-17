# Home coordinated patch deployment

Home runs API/identity 1.2.3 with oldaplib 1.2.2; on-demand tools select 1.2.2
with the same library. Immutable release selection: `releases/home-1.2.3.json`.
Only API/identity containers changed. Harvester runtime, frontends, Jena and Redis
are unchanged. No business-data writes, imports, migrations or production updates.

All 20 routine-updater tests pass. Live public and authenticated reads verify
20 media and three linked entries each, including the 255-medium entry. Title
fulltext finds 21 records and extracted-text fulltext finds 48 records for both
identities. API health, archive HTTPS and tools image versions pass; final plan
reports no changes. These checks do not write test records into home.

Reapply with `make deploy-home RELEASE_FILE="$PWD/releases/home-1.2.3.json"`.
Rollback with the same target and `releases/home-1.2.3-rollback.json`; private
configuration backup: `/opt/oldap/compose/routine-update-20261119T222938694854Z`.
Use the established protected become-vars file or interactive sudo prompt.

Python consumers must handle set-valued `subPropertyOf`; API singleton wire
values remain strings. No frontend support for editing multiple parents is
introduced by this deployment. Full evidence: [receipt](patch-home-1.2.3-results.json).

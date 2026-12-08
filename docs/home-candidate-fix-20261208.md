# Home candidate-query correction — 2026-12-08

Home runs API/oldaplib 1.2.13 with the existing FasnachtsPage 0.1.63.
The corrected library resolves the requested class and schema descendants before
checking instantiated classes. This fixes the measured candidate-query class
selection bottleneck; permission and source-filter logic are unchanged.

The accepted immutable API index is pinned in
`releases/home-candidate-fix-20261208.json`. Both architectures passed 88 offline
image tests and packaged disposable Jena 1.2.9 transaction, identity, isolation
and coordinated-restart checks before publication. The local scale fixture uses
1,200 synthetic KIMnet records with dates, source filters and current permission
revocation checks; see `../../oldaplib/docs/search_resource_candidates.md`.

Guarded plan/apply changed only API and identity. API/library report 1.2.13 and
health is OK with Jena reachable. The follow-up plan has no changes. All six
sibling container IDs, including frontend, Jena and Redis, are retained; captured
scheduler properties are identical. Batch timer units remain absent on Home.
No data/model import, service distribution update or schedule change occurred.
Production was not contacted and remains unchanged.

Anonymous browser acceptance passes with normal TLS: 48-row pages, stable/disjoint
paging, detail/back restoration, nine pages with 43 rows on the last, first/last
number buttons without redundant double arrows, and 320/390/1440px navigation.
KIMnet shows five objects and seven media; overall counts remain 427 objects,
15 events and 673 media. No JavaScript or content API errors were observed.

An additional anonymous read-only API request contains 1,200 candidate IRIs:
five existing KIMnet objects and 1,195 synthetic nonexistent IRIs. All three
requests return exactly those five objects; the count is five. Median request
time is 303.1ms. This tests a large request against installed Home, not 1,200
stored matching Home objects; the separate disposable fixture covers 1,200
matching dated records. No fixture data was inserted on Home.

Three fresh browser contexts before/after with images blocked identically give
median first results 461.8→486.0ms and supplemental completion 1,517.3→794.7ms.
Image attempts remain eight. These small-Home measurements do not forecast
Production performance or external image delivery. Detailed evidence is in
`home-candidate-fix-20261208-results.json`.

## Rollback and evidence

The prior API/library 1.2.12 index is recorded in the receipt. A rollback uses
that API-only selection through the same guarded routine plan/apply workflow;
never reset the database or manually overwrite Compose/environment files.
Private updater backup:
`/opt/oldap/compose/routine-update-20261208T160856680163Z`.
Private host snapshots, plans and acceptance artifacts:
`~/Library/Application Support/OLDAP/releases/20261208-home-candidate-fix/`.
Unrelated setup changes, including `releases/current.json`, are preserved.

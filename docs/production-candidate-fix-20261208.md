# Production candidate-query correction — 2026-12-08

Production now runs Home-accepted API/oldaplib 1.2.13 and FasnachtsPage 0.1.63.
The corrected class-selection helper resolves the target and its schema
descendants before checking instantiated classes. Candidate/source restrictions
and current authorization remain unchanged. The earlier 1.2.12 attempt failed
KIMnet acceptance and was rolled back; this release contains the separately
benchmarked correction, not the rejected image.

Immutable image selection: `releases/production-candidate-fix-20261208.json`.
API images passed 88 offline tests per architecture and packaged disposable
Jena 1.2.9 transaction, identity, network-isolation and coordinated-restart
acceptance. The exact published library wheel passed 77 tests, including 1,200
synthetic dated KIMnet records and permission revocation. Home acceptance is in
`home-candidate-fix-20261208.md`.

Guarded plan/apply replaced only API, identity and frontend. API/library report
1.2.13, health is OK, Jena is reachable, and the final plan has zero changes.
Five sibling container IDs/images (Jena, Redis, Caddy, oldap-app and SALSAH)
remain unchanged. All captured timer properties are identical: KIMnet remains
enabled Sunday 05:45 Europe/Zurich, general harvesting Sunday 05:00; the backup
timer was already disabled/inactive and remains so. No import, data/model
migration, service distribution update or schedule change was performed.

Anonymous browser acceptance passed with normal TLS: 48-row pages, disjoint
paging, detail/back restoration, first/last numbered navigation and 320/390/1440px
layouts. The KIMnet filter completed in 1,711.6 ms and showed 971 objects plus
1,144 media. Its first, second and last UI pages passed (21 pages, 11 final rows).
The original candidate/source-filter request was read across all 21 API pages:
exactly 971 distinct resources returned, matching the full candidate set, and
the count was 971. Median API page time was 489.9 ms, maximum 613.0 ms. No
JavaScript or content API errors were observed; no data was written.

Three fresh anonymous browser contexts with images blocked equally retained 1,394 objects, 15 events and 1,810 media. Median first results
improved 8,314.7→514.6 ms; supplements completed at 1,583.9 ms rather than
8,315.4 ms. Image attempts fell 1,008→11. These exclude external image delivery.

## Rollback and evidence

The prior API/library 1.2.11 and frontend 0.1.62 selections are retained in
`production-candidate-fix-20261208-results.json`. Rollback uses those partial
image selections through the same guarded routine plan/apply, not a database
restore or manual Compose overwrite.
Private updater backup:
`/opt/oldap/compose/routine-update-20261208T161632633842Z`.
Private snapshots, plans, logs and browser evidence:
`~/Library/Application Support/OLDAP/releases/20261208-production-candidate-fix/`.
Home and unrelated local setup changes, including `releases/current.json`, remain
unchanged.

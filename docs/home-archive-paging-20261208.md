# Home archive paging release — 2026-12-08

Home now runs API/library 1.2.12 and FasnachtsPage 0.1.63. The frontend shows 48
objects/events per page, loads supplemental metadata progressively, defers
offscreen previews, and retains complete counts/grouping. Numbered navigation
keeps the first and last numbers visible with previous/next arrows and total
pages. The API/library add permission-aware `resourceIris` candidate restriction;
empty sets match nothing and every page rechecks access.

The accepted AMD64/ARM64 images are pinned in
`releases/home-archive-paging-20261208.json`. This partial selection changes only
API/identity and FasnachtsPage; it does not use the unrelated `current.json`.
Both application images passed their package/browser/route release checks before
publication; API acceptance includes packaged Jena 1.2.9 transactions, identity,
isolation and restart verification with third-party dependency parity.

The image-only `plan-home` showed exactly the intended two selections. Apply
restarted three consumers: API, identity and frontend. Follow-up plan reports no
configuration changes. API/library report 1.2.12, API health is OK, Jena is ready,
and the selected digests match the running consumers. Jena, Redis, Caddy,
oldap-app and SALSAH retain their container IDs. No import, model mutation,
schedule activation or service distribution update occurred. KIMnet and other
batch timer units remain absent on unscheduled Home. Production was not contacted.

Anonymous browser acceptance passes with normal TLS: version 0.1.63, 48 initial
rows, 43 on the last page, disjoint/stable paging, detail/back restoring page 2,
KIMnet 5 objects/7 media and correct total counts. Numbered endpoint navigation has
no double arrows and fits 320/390/1440px with 44px touch targets. No JavaScript or
content API errors were observed.

Three fresh browser contexts before and after, using the same 427 objects/15 events/
673 media and identically blocked external images, give median first results
1,930.5→615.9ms; supplemental metadata completes at 1,517.2ms after deployment.
Image attempts fall 62→8. These are Home navigation measurements, not external
image-delivery or Production performance claims. Detailed results are in
`home-archive-paging-20261208-results.json`.

## Rollback and evidence

Private updater backup:
`/opt/oldap/compose/routine-update-20261208T114246030989Z`.
Previous API/frontend digests are recorded in
`docs/home-archive-paging-20261208-results.json`; these were verified against the
running Home containers before the release. The updater handles failed
activation with its guarded rollback. A later voluntary rollback uses the same
image-only workflow with the verified prior selection; do not reset the database
or overwrite environment/lock files manually.

Private logs, host snapshots, exact rollback selector and browser evidence:
`~/Library/Application Support/OLDAP/releases/20261208-home-archive-paging/`.
The initial SSH timeout was resolved by the user disabling VPN before any remote
work. 20 fixture tests for the existing routine updater passed. Existing foreign
setup work, including its `current.json`, remains unstaged and unchanged.

Source behavior and local measurements:
`../../FasnachtsPage/docs/archive-overview-paging.md`.

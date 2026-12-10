# Production grouped archive release, 2026-12-11

FasnachtsPage 0.1.64, API/library 1.2.14, tools 1.2.8 and standard/OCR harvesters 0.1.22 use the five Home-accepted registry digests. The guarded routine update replaced the API, identity and frontend containers. Jena, Redis, proxy and sibling application container IDs matched the pre-release snapshot. Tools passed an isolated, offline package-version check on the Production host and is available on demand.

The private KIMnet overlay and installation metadata also select the accepted standard harvester. The guarded pin update verified an image-only change. Its nonpersistent timer was temporarily stopped and restored. All captured timer properties, including next and last trigger times, matched the previous state. KIMnet is scheduled for Sunday at 05:45 Europe/Zurich, after the general harvest at 05:00. The Jena backup timer is active for 03:15. The legacy backup timer is disabled.

The final routine plan confirmed the installed selectors. The effective KIMnet plan reported identical old and new pins. The public archive and API health returned HTTP 200 with Jena reachable. OPTIONS on the cataloguing route advertised POST. See the [release pins](../releases/production-archive-media-20261211.json) and [verification receipt](production-archive-media-20261211-results.json).

The anonymous browser found 1,322 default results on 28 pages and 1,695 unfiltered results on 36 pages. The KIMnet filter returned 950 and 971 results respectively. All four complete IRI sets matched independent OLDAP reads. First cards appeared after 2.658 s. Median page times ranged from 230 to 249 ms and paging issued zero additional search requests. Searching for Mackiswil opened medium 204 of 255. No JavaScript errors were observed.

## Rollback

Use `releases/production-archive-media-20261211-rollback.json` with the [routine image plan/apply workflow](routine-production-updates.md). For KIMnet, also follow the [private image update workflow](kimnet.md#updating-an-installed-image) with the rollback selector's standard harvester digest. Keep its timer stopped until both phases verify, then restore its previous state. Tools remains available by its previous digest. These steps roll back the application images and job selections.

Private updater backups are `/opt/oldap/compose/routine-update-20261210T233601653059Z` and `/opt/oldap/compose/kimnet-pin-update-jdzs8ybe`.

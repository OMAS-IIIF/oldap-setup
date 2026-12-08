# Production archive paging attempt — 2026-12-08

Production promotion of the Home-tested API/library 1.2.12 and FasnachtsPage
0.1.63 failed functional acceptance and was rolled back to API/library 1.2.11
and frontend 0.1.62. Do not redeploy the candidate selection until the large
KIMnet source-filter regression is fixed and verified.

## Evidence and failure

The guarded image-only plan/apply replaced only API, identity and frontend.
API health/Jena readiness passed, five sibling container IDs and all captured
timer properties stayed unchanged, and the candidate follow-up plan was clean.

Three fresh anonymous browser contexts retained 1,394 objects, 15 events and
1,810 media. With external images blocked equally, median first results improved
8,811.3→886.7ms; supplemental metadata completed in 8,245.6ms (previously
8,811.8ms). Image attempts fell 1,008→11. Numbered navigation, mobile layout and
detail/back checks passed. These partial successes do not constitute acceptance.

The Production KIMnet source filter supplies 971 candidate IRIs (about 46KB).
Its page request remained pending beyond 60 seconds after counts appeared,
leaving the archive loading indicator visible. Jena used approximately one CPU
core while API health still responded in 24ms. Home's five KIMnet examples had
not exercised this query size. Local investigation and representative-scale
regression verification are required before another promotion.

## Rollback and preserved scope

Rollback uses the verified pre-deployment partial image selection through the
same guarded plan/apply workflow, without resetting data or restarting Jena.
The attempted candidate selector is retained as historical evidence in
`releases/production-archive-paging-20261208.json`, not as the active release.
All original image references and image IDs were restored; five sibling container
IDs and timer properties remained identical. API/library 1.2.11 are healthy,
and the final rollback plan reports zero changes. The restored frontend 0.1.62
renders all 971 KIMnet objects and 1,144 media with no JavaScript/API errors.

Final image/health/timer verification and rollback results are in
`production-archive-paging-20261208-results.json`.

No imports, model changes, data changes, infrastructure update or schedule
changes were performed. KIMnet remains enabled Sunday 05:45 Europe/Zurich;
general harvesting remains enabled Sunday 05:00. The old backup timer was already
disabled and is preserved as found. Home and unrelated setup edits remain unchanged.

Private initial updater backup:
`/opt/oldap/compose/routine-update-20261208T151017421056Z`.
Private host snapshots, logs, exact prior image selector and browser evidence:
`~/Library/Application Support/OLDAP/releases/20261208-production-archive-paging/`.

Bounded diagnostic logs also showed mobile-media lifecycle claims returning 503
because their service JWT configuration was unavailable, and an identity startup
control-socket read-only-filesystem warning. Their pre-release baseline was not
captured; neither was established as the cause of the KIMnet filter failure.
They were not changed in this rollout.

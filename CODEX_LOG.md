### Update 2026-12-26 22:55
- Decisions: Promote the tested API 1.2.22 multiarch digest to Home and Production with oldaplib 1.2.17.
- Implementation: Verified both architectures with 102 tests, 144 subtests and disposable Jena each. Verified running images, bounds, health and full plans on both hosts. See docs/api-1.2.22.md.
- Open: None for this deployment.
- Risks/Assumptions: No TGB write or migration. Previous pins restore the numeric comparison defect.

### Update 2026-12-24 01:13
- Decisions: Retain the verified Production import image.
- Implementation: Normalized 108 URL datatypes. Verified all 811 strings, other metadata, isolated import validation and public search. See docs/production-serverurl-20261224.md.
- Open: None for this rollout.
- Risks/Assumptions: Live tests exercised import persistence without a full ZIP upload.

### Update 2026-12-24 01:12
- Decisions: Preserve the Production API baseline and apply only the verified ZIP import change.
- Implementation: Pin the candidate and rollback images. Rehearsed 108 conversions with byte-identical rollback. See docs/production-serverurl-20261224.md.
- Open: Verify deployment and committed inventory.
- Risks/Assumptions: Image rollback removes the import correction.

### Update 2026-12-24 01:05
- Decisions: Extend the guarded position migration with an explicit server URL mode. Deploy only the Home API selection.
- Implementation: Verified the import checks in an isolated Home transaction. Retyped 132 server URLs, verified all 655 strings, other metadata and public search. See docs/home-serverurl-20261224.md.
- Open: Production remains unchanged.
- Risks/Assumptions: Image rollback restores the old import behavior. The data procedure preserves hostnames and paths.

### Update 2026-12-24 00:50
- Decisions: Keep the verified Production API and identity digest.
- Implementation: Confirmed HTTP 409 rollback and normalized 314 legacy positions. All 322 original numeric values matched after private fixture cleanup. Verified position editing, public search and zero outstanding conversions.
- Open: None for this rollout.
- Risks/Assumptions: The schema repair preserves numeric values. Details and recovery are in docs/production-position-20261224.md.

### Update 2026-12-24 00:46
- Decisions: Apply the Home-tested OLDAP update verification to the Production API and identity image.
- Implementation: Verified the pinned base, isolated regression tests, registry digest and scoped plan. Backed up 322 media positions including 314 legacy literals.
- Open: Test rejection before migration and verify the corrected values after commit.
- Risks/Assumptions: See docs/production-position-20261224.md for recovery and package labels.

### Update 2026-12-24 00:43
- Decisions: Apply the checked oldaplib update path to Home API and identity only. Repair xsd:int positions with a reviewed Home inventory.
- Implementation: Added transactional rehearsal, digest checks, exact readback and regression tests. Verified HTTP 409 rollback, migrated 314 existing positions plus the fixture and confirmed 0 to 7 in the editor. See docs/home-position-20261224.md.
- Open: Production remains unchanged.
- Risks/Assumptions: Backport retains package labels. Identify the Home build by digest. Image rollback does not revert RDF.

### Update 2026-12-24 00:22
- Decisions: Keep Production frontend 0.1.74 after acceptance.
- Implementation: Verified deployed digest, full plan, private SPZ upload, position-only edit, public search and complete cleanup. See docs/production-fields-20261224.md.
- Open: None for this release.
- Risks/Assumptions: Mobile verification used Chrome emulation.

### Update 2026-12-24 00:19
- Decisions: Select FasnachtsPage 0.1.74 for Production only.
- Implementation: Verified the installed stack, build sources, Chrome acceptance, image digest and single-service plan. Recorded recovery in docs/production-fields-20261224.md.
- Open: Apply and verify a private synthetic upload.
- Risks/Assumptions: Use the Production image to retain its schema and search behaviour.

### Update 2026-12-23 23:48
- Decisions: Keep Home frontend 0.1.74 after live verification.
- Implementation: Verified full deployment, private SPZ upload and content metadata, position-only update, reload and removal of the synthetic records and asset. See docs/home-fields-20261223.md.
- Open: None for Home.
- Risks/Assumptions: Home hostnames used per-process LAN resolution. Production is unchanged.

### Update 2026-12-23 23:46
- Decisions: Select FasnachtsPage 0.1.74 for Home only.
- Implementation: Verified the installed release and source delta, tested the AMD64 image in Chrome and confirmed a single-service plan. Recorded rollback and checks in docs/home-fields-20261223.md.
- Open: Deploy and test a private synthetic upload.
- Risks/Assumptions: The Home image retains environment-specific search and schema changes.

### Update 2026-12-23 00:34
- Decisions: Retain the deployed Production frontend after acceptance.
- Implementation: Verified the full plan, both list pages and return navigation, PDF previews, editor publication and public SPZ access. Removed the fixture and confirmed the original search counts.
- Open: None for this rollout.
- Risks/Assumptions: Mobile checks used Chrome touch emulation. See docs/production-editor-20261223.md.

### Update 2026-12-23 00:30
- Decisions: Select FasnachtsPage 0.1.73 for Production, retaining all other images.
- Implementation: Verified the full installed release and scoped image plan. Restored two absent Protokolle previews using the installed PDF renderer and verified both payloads.
- Open: Apply the frontend selection and verify publication and list previews.
- Risks/Assumptions: See docs/production-editor-20261223.md for rollback and checksums.

### Update 2026-12-23 00:19
- Decisions: Apply the scoped admin preview fix on Home only.
- Implementation: Replaced fasnachts-page only. The full plan matched all pins. Chrome verified all 37 entries over two pages and back without a rejected search.
- Open: Separate missing PDF derivatives on Home. See docs/home-previews-20261223.md.
- Risks/Assumptions: Distinguish this 0.1.73 rebuild by digest. No media, API or Jena updates.

### Update 2026-12-23 00:10
- Decisions: Keep the verified 0.1.73 Home frontend selection.
- Implementation: Applied the scoped release, verified all pins, published a synthetic SPZ through the deployed editor and confirmed anonymous delivery, CORS and cleanup.
- Open: Investigate the separate admin list thumbnail request rejected by Jena with HTTP 413.
- Risks/Assumptions: Only fasnachts-page restarted. Production unchanged. See docs/home-editor-20261223.md.

### Update 2026-12-23 00:07
- Decisions: Select only the 0.1.73 Home frontend backport for deployment.
- Implementation: Pinned the browser-tested AMD64 image and previous digest. The complete preflight matched Home and the scoped plan changes only fasnachts-page.
- Open: Apply and verify media publication on Home.
- Risks/Assumptions: Home retains the 0.1.68 search baseline. See docs/home-editor-20261223.md.

### Update 2026-12-22 00:27
- Decisions: Deploy additive published media links on Production.
- Implementation: Pinned API, identity and frontend releases with rollback. Verified all seven selections, Jena 1.2.16, 36 setup tests and synthetic fixture cleanup. See oldap-setup/docs/production-link-20261222.md.
- Open: No rollout tasks outstanding.
- Risks/Assumptions: Cleanup used a receipt-bound transaction for the synthetic pair only. Published links remain protected.

### Update 2026-12-22 00:14
- Decisions: Deploy additive published media links on Home only.
- Implementation: Pinned the API/identity and frontend backports and recorded rollback. Verified all seven pins, Jena, 36 setup tests and the public synthetic lifecycle. See oldap-setup/docs/home-link-20261222.md.
- Open: Separate Production decision.
- Risks/Assumptions: Published links block returns. Cleanup used a receipt-bound transaction for the synthetic pair only. No general unlink command.

### Update 2026-12-21 23:46
- Decisions: Enable Production SPZ alongside GLB without API or ontology changes.
- Implementation: Pinned the Fasnacht-only image and rollback. Verified seven release pins, Jena 1.2.16, both SPZ gates, 36 deployment tests and synthetic cleanup. See oldap-setup/docs/production-spz-20261221.md.
- Open: Physical iPhone measurements and natural token expiry were not tested live.
- Risks/Assumptions: Preserve compatible readers when disabling new uploads.

### Update 2026-12-21 23:35
- Decisions: Pin the scoped Home SPZ web image and keep the GLB gate active.
- Implementation: Applied the frontend-only plan and SPZ overlay. Verified all seven pins and Jena distribution, 36 setup tests, public reads, CORS and complete cleanup. See docs/home-spz-20261221.md.
- Open: Physical iPhone, separate Production decision and durable API fix for Jena empty-area deletion.
- Risks/Assumptions: Synthetic model only. One-off guarded reifier serialization removed the empty test workspace. Installed API unchanged.

### Update 2026-12-21 01:35
- Decisions: Deploy production-specific AMD64 3D builds and enable UI uploads after verified reads. Preserve existing data and permissions.
- Implementation: Pinned production API and identity, then frontend after media activation. Verified Jena manifest, repeat plan, both health checks, 32 CORS cases and complete fixture disposal. See docs/production-glb-20261221.md.
- Open: Physical touchscreen acceptance and Piccolo publication rights.
- Risks/Assumptions: Browser touch input was emulated. Base package versions are unchanged, so use digest pins.

### Update 2026-12-21 01:07
- Decisions: Pin scoped Home AMD64 3D backports, retaining Jena and existing production selections. Enable frontend uploads after verified reads.
- Implementation: API and identity, media services, Caddy and frontend accepted. Confirmed all seven image selections and full service manifest, 22 setup tests, 24 CORS cases, browser rendering and anonymous withdrawal. See docs/home-glb-20261221.md.
- Open: Private BMG Trash fixture remains after guarded deletion returned 403. No permissions changed.
- Risks/Assumptions: Controller required explicit Home LAN name mappings. Retain the media image bundle for recovery.

### Update 2026-12-19 23:27
- Decisions: Deploy API and identity 1.2.21 to production. Keep exporter active without project membership, administrative permissions or roles.
- Implementation: Pin the accepted multi-architecture image and rollback reference. Verified seven Jena files, unchanged infrastructure, API health, exporter login and listing, 404 for hidden and missing folder estimates, HTTP 200 on worker polls and a clean repeat plan. 21 setup tests passed.
- Open: No live ZIP job created. Full ZIP workflow exercised in isolation.
- Risks/Assumptions: Image rollback does not restore permissions. Private backups under /opt/oldap/compose/routine-update-20261219T222616767379Z and /opt/oldap/compose/exporter-permissions-jwa9mncb.

### Update 2026-12-19 02:37
- Decisions: Deploy API/identity 1.2.20 to production only. Provision mobilemedia without roles, projects or admin permissions. Use the existing media worker signing key and a separate production password.
- Implementation: Pin the published image and rollback digest. Select mobile-media-api-compose.yml for the API alone. Verify login, private file permissions, empty claims returning HTTP 204 from the worker, four archive checks with 1,397 hits each, and unchanged repeat plan. Passed 21 setup tests.
- Open: No real upload was created in production. Keep API and media worker secrets synchronized during future rotation.
- Risks/Assumptions: Image rollback retains the credential overlay. Private backups under /opt/oldap/compose/mobile-media-update-jwoilu0f and /opt/oldap/compose/routine-update-20261219T013638918291Z. Jena, Redis, frontends and media worker were not replaced.

### Update 2026-12-19 02:18
- Decisions: Activate Jena service 1.2.16 and API/identity 1.2.19 with oldaplib 1.2.16 on Production. Keep Home on its existing selection.
- Implementation: Pin production-jena-identity-20261219 and rollback, split service defaults and verify all seven installed files, idle setting, package versions, request IDs and readiness. Repeat plan unchanged. Four Chromium sessions returned 1,397 hits each without 5xx. Service workflow tests passed (16 plus eight subtests).
- Open: Monitor archive failures. Periodic 503s on internal mobile-media lifecycle claims predate this update (see docs/production-archive-paging-20261208.md).
- Risks/Assumptions: No data migration. Rollback receipts under /opt/oldap/compose/service-update-kb8q59h1/selection and /opt/oldap/compose/routine-update-20261219T011713221677Z.

### Update 2026-12-19 01:52
- Decisions: Promote API 1.2.18 with oldaplib 1.2.15 and FasnachtsPage 0.1.72 to production only.
- Implementation: Record production-list-prefix-20261219 and rollback pins. Verified installed versions, Jena manifest, unchanged Redis, Jena and app containers, API health and a clean repeat plan. First searches returned 1,640 compact roles, 17 classifications and 1,409 types. Four independent Chromium sessions each returned 1,397 hits with 54 duplicates suppressed.
- Open: No archive 5xx during verification. Earlier transient errors remain a separate issue.
- Risks/Assumptions: No data migration. Private backup in /opt/oldap/compose/routine-update-20261219T005124262934Z.

### Update 2026-12-19 01:20
- Decisions: Deploy API 1.2.17 (including identity), app 0.2.14 and FasnachtsPage 0.1.71 to production only.
- Implementation: Recorded production-public-role-20261219 release and rollback pins. Verified Jena 1.2.9 files, unchanged Jena and Redis containers, API health, public pages and a clean repeat plan.
- Open: Early anonymous archive checks returned 1,441 or 1,451 hits and intermittent 500/503 responses. The final five runs matched the pre-deployment 1,397 hits without server errors. Cause undetermined.
- Risks/Assumptions: No migration or live permission edits. Private rollback backup in /opt/oldap/compose/routine-update-20261219T001812095106Z.

### Update 2026-12-19 00:16
- Decisions: Check the active Jena release when snapshots include historical installations.
- Implementation: Resolve the archived Compose override, verify the mount, build digest and Fuseki hash. Added five regression cases. All 20 database sync tests pass.
- Open: Media files remain a separate transfer.
- Risks/Assumptions: Legacy snapshots without a selected override still require matching builds.

### Update 2026-12-18 00:58
- Decisions: Preserve separate Home and Production image selections, verify the complete Jena 1.2.9 package and exclude private RDF archives.
- Implementation: Consolidated pending November and December records, backup and SMTP changes, guarded service releases and development database sync. Verified both distributions, ten image digests, five Ansible syntax checks and 81 tests with 40 subtests.
- Open: No live application, service or database changes during cleanup. Review the target-specific plan before the next release.
- Risks/Assumptions: Home retains its existing writer. Mixed incompatible Fuseki evidence blocks snapshot preparation.

### Update 2026-12-18 00:48
- Decisions: Use scoped production pins and preserve Home and all schedules.
- Implementation: Verified additive model, guarded backfill, frontend and both harvester selectors plus private KIMnet. See docs/production-holdings-20261218.md.
- Open: Observe the next scheduled harvest.
- Risks/Assumptions: Image rollback leaves additive metadata in place.

### Update 2026-12-15 11:38
- Decisions: Preserve strict mount checks and include optional statistics in offline API snapshots for both environments.
- Implementation: Added directory validation, shared archive roots, Home restore allowance, installer reopen dependency and regression tests. Deployed only the shared snapshot task to production. Verified its hash, 11 live preflight checks and 22 local tests. Released the verified lock for 20261215T021503Z-3b4206bd via its systemd unit and checked flock availability.
- Open: Verify the next matched snapshot and Borg receipt. Last confirmed receipt is 20261214T021500Z-a5da6774.
- Risks/Assumptions: No daytime downtime or full backup during repair. Receiver correctly rejected stale publication.

### Update 2026-12-15 00:39
- Decisions: Enable production page counts and local DB-IP Country Lite lookup.
- Implementation: Applied verified API/identity and frontend pins plus explicit storage and site policy. Confirmed two landing checks (VPN unknown, external CH), unchanged infrastructure and a clean final plan.
- Open: Refresh the MMDB manually and recheck the peer after network changes.
- Risks/Assumptions: IP-based country estimates may be unknown. No named production login used.

### Update 2026-12-15 00:27
- Decisions: Publish versioned images and enable page statistics on Home only.
- Implementation: Applied scoped image pins and the separate Home policy. Verified two persistent views, unchanged infrastructure and a clean final plan.
- Open: Production promotion is separate.
- Risks/Assumptions: Country unknown without MMDB. Authenticated reporting verified with local fixtures only.

### Update 2026-12-15 00:16
- Decisions: Prepare an explicit statistics overlay separate from routine image changes.
- Implementation: Added isolated site policies, persistent storage mapping, scoped rollback pins and deployment checks. 22 offline setup tests passed.
- Open: Publish accepted images, verify registry pins and plan Home before activation. Production promotion is separate.
- Risks/Assumptions: No host changes. Country data requires a separate MMDB and verified proxy configuration.

### Update 2026-12-14 22:32
- Decisions: Promote the Home-accepted application and media images to Production.
- Implementation: Verified the four media services and API, identity and both frontend digests. Recorded production-only pins and rollback details.
- Open: Monitor media host /var free space (1.1 GB).
- Risks/Assumptions: Final plan unchanged. Health, public browser and route checks passed. No authenticated edits, imports or schedule changes.

### Update 2026-12-14 21:40
- Decisions: Activate the coordinated release on Home only.
- Implementation: Verified mediahelper and three workers, API/identity, both frontends, routine harvester pins and the private preview overlay. Documented rollback.
- Open: Production promotion remains separate.
- Risks/Assumptions: Final plan clean. Jena and Redis unchanged. HTTP and anonymous browser smoke checks passed.

### Update 2026-12-14 21:26
- Decisions: Use scoped Home image selections and retain independent rollback pins.
- Implementation: Prepared API 1.2.15, FasnachtsPage 0.1.67, oldap-app 0.2.13, harvesters 0.1.24 and unchanged tools 1.2.8. Verified the installed preview pin separately.
- Open: Activate after mediahelper acceptance.
- Risks/Assumptions: Plan verified against installed images. Offline Home OCR output matched the 171-byte reference. No imports or schedules.

### Update 2026-12-14 00:36
- Decisions: Deploy KIMnet priority to Production with scoped image pins.
- Implementation: Activated FasnachtsPage 0.1.66 and harvester 0.1.24, verified OCR parity, unchanged schedules, healthy services and the exact 54 suppressed copies.
- Open: Verify the next scheduled run on December 20. No import was triggered.
- Risks/Assumptions: Previous selections and rollback instructions are in oldap-setup/docs/production-kimnet-priority-20261214.md.

### Update 2026-12-13 00:06
- Decisions: Deploy only FasnachtsPage 0.1.65 to Production after the scheduled backup.
- Implementation: Verified the running OCI version and revision, unchanged sibling containers and schedules, public endpoints and a no-change final plan. See docs/production-fasnacht-0.1.65.md.
- Open: None for this image deployment.
- Risks/Assumptions: The previous frontend digest is recorded as a scoped rollback selector.

### Update 2026-12-11 01:11
- Decisions: Create the missing Europeana organisation at its referenced IRI and deploy harvester 0.1.23 on Home before Production.
- Implementation: Verified anonymous detail and all 286 contributor matches on each host. Updated routine standard/OCR and private KIMnet pins, with unchanged runtime containers and schedules. See docs/europeana-provider-20261211.md.
- Open: None for this release.
- Risks/Assumptions: Home and Production have distinct previous KIMnet pins. Use each host's recorded rollback evidence.

### Update 2026-12-11 00:37
- Decisions: Promote the five Home-accepted grouped archive image digests to Production; update the private KIMnet pin using its existing coordinator.
- Implementation: Replaced API/identity/frontend and updated standard/OCR jobs and on-demand tools. Final image plans and timer restoration verified. All four complete public IRI sets matched independent reads, including 971 unfiltered KIMnet entries. See docs/production-archive-media-20261211.md.
- Open: None for this release.
- Risks/Assumptions: Production tools is available by digest. A rollback must restore the routine selections and the separate private KIMnet pin.

### Update 2026-12-11 00:23
- Decisions: Activate the grouped archive and catalogue-image release on Home using five registry digest pins and the verified previous Home selection.
- Implementation: Replaced API, identity and frontend. Updated tools and batch selectors. Verified health, final no-change plan and anonymous archive queries across 8 and 16 pages. See docs/home-archive-media-20261211.md.
- Open: Home Docker/root filesystem has 1.4 GiB free after activation.
- Risks/Assumptions: Dataset storage is separate. Existing batch schedules and running sibling container identities were preserved.

### Update 2026-12-08 17:18
- Decisions: Promote Home-accepted API/library 1.2.13 and frontend 0.1.63 to Production after the class-selection correction; preserve all data/model/scheduler state.
- Implementation: Guarded partial-image plan/apply replaces only API/identity/frontend; health, five retained sibling IDs/images, timer equality and final no-op plan pass. KIMnet browser filter completes in 1,711.6ms; all 971 distinct candidate resources and count verified across 21 API pages (median 489.9ms), with 1,144 media and final UI page of 11 rows. General paging/detail-back/mobile checks pass. See docs/production-candidate-fix-20261208.md.
- Open: None for this promotion; future data/import or infrastructure changes remain separate work.
- Risks/Assumptions: Read-only anonymous browser measurements exclude image delivery; three-run first-result median 8,314.7→514.6ms, supplements 8,315.4→1,583.9ms. Home and unrelated setup changes/current.json retained. KIMnet remains Sunday 05:45; existing disabled backup timer unchanged.

### Update 2026-12-08 17:11
- Decisions: Deploy the class-selection correction to Home only; retain frontend, Jena, other consumers and all schedules. Production is not contacted.
- Implementation: Accepted API/library 1.2.13 index 0e0cf1db15a8 activates through guarded API-only plan/apply; exactly API/identity replaced, six sibling IDs and timer states retained, health and final no-change plan pass. Browser paging/detail/mobile/KIMnet checks pass. A 1,200-IRI read-only request (five actual KIMnet IDs plus 1,195 missing IDs) returns the correct five rows/count; median 303.1ms. See docs/home-candidate-fix-20261208.md.
- Open: User Home acceptance before any renewed Production promotion; the larger matching-object scale test remains the separate disposable fixture.
- Risks/Assumptions: No imports, model/data changes, Jena update, timer activation or Production mutation. Home first-result median 461.8→486.0ms; supplemental completion 1,517.3→794.7ms with images blocked equally. Foreign setup changes/current.json preserved.

### Update 2026-12-08 16:17
- Decisions: Roll back the Production archive paging promotion after the large KIMnet source filter failed acceptance; retain Home unchanged.
- Implementation: Candidate API/library 1.2.12 + frontend 0.1.63 improved first rows 8.811→0.887s, but the 971-IRI KIMnet request remained pending beyond 60s. Guarded rollback restores API/library 1.2.11 + frontend 0.1.62; all original image IDs, five sibling container IDs and timer properties verified, final plan unchanged. See docs/production-archive-paging-20261208.md.
- Open: Fix and test large candidate queries locally before another promotion; successful first-page timings are not release acceptance.
- Risks/Assumptions: No data/model/import changes or Jena restart. KIMnet Sunday 05:45 retained; unrelated setup work and current.json preserved.

### Update 2026-12-08 12:44
- Decisions: Deploy archive paging only to Home, using accepted API/library 1.2.12 and frontend 0.1.63 digests; retain all other services and schedules.
- Implementation: Image-only plan/apply/no-change replay pass. API/identity/frontend replaced; five other container IDs unchanged, Jena ready. Anonymous paging/filter/detail/mobile checks pass; Home median first rows 1.931→0.616s, external images blocked equally. See docs/home-archive-paging-20261208.md.
- Open: User Home acceptance; Production promotion remains a separate request.
- Risks/Assumptions: No model/data/import/timer changes or Production access. Exact rollback retained; unrelated setup work and current.json preserved.

### Update 2026-12-08 01:27
- Decisions: Complete Home-accepted Production promotion and guarded KIMnet metadata reconciliation; retain existing schedules.
- Implementation: Accepted API/lib 1.2.11, tools 1.2.7, harvester 0.1.21 and frontend 0.1.62 verified; Java/Redis unchanged. Minimal model delta backed up. Reconciled 971 parents/1,144 images with complete public readback and nine browser checks; timer restored Sunday 05:45. See docs/production-kimnet-deployment-20261208.md.
- Open: Normal scheduled-run monitoring; no extra harvest started.
- Risks/Assumptions: Retain exact image/model backups and resource history; unrelated pending setup changes remain unstaged.

### Update 2026-12-07 23:49
- Decisions: Deploy the coordinated KIMnet release exclusively to Home; Production/current release selection unchanged.
- Implementation: API/library 1.2.11, tools 1.2.7, harvester 0.1.21 and frontend 0.1.62 published and verified on Home. Minimal model delta backed up and checked; private KIMnet pin/runner updated with interruption recovery. Final plan has zero changes; public UI and API health pass. See docs/home-kimnet-20261207.md and its receipt.
- Open: User Home acceptance before Production; no import/schedule activation performed.
- Risks/Assumptions: Existing Java 1.2.9/Redis retained; model rollback requires checking unclassified records. Pre-existing unrelated setup edits remain unstaged.

### Update 2026-12-07 02:24
- Decisions: Maintain the private KIMnet image pin separately from routine batch selectors; require reviewed hashes and existing coordination locks for changes.
- Implementation: Added a guarded image-only updater with full effective Compose comparison, private durable rollback evidence and concurrent-edit protection. Documented the stopped-timer workflow; seven focused offline tests cover preservation, locking, drift and rollback. Production patch validation retained unchanged API/Jena/Redis containers and passed real-expiry read-only authentication plus matching native OCR output/runtime checks.
- Open: Import resumption and timer lifecycle remain separate operator actions; this updater never starts jobs.
- Risks/Assumptions: Production requires existing regular lock files and no active batch or recovery maintenance. Preview-only Home without shared coordination is unsupported. Unrelated pending setup changes remain untouched.

### Update 2026-12-07 01:30
- Decisions: Activate production KIMnet Sunday 05:45 Europe/Zurich after the user moved the original 03:15 slot because of the daily backup collision. Skip missed runs rather than adding unconfirmed catch-up behavior.
- Implementation: Added production-only schedule playbook and systemd oneshot/timer using the installed launcher/mail environment and existing locks. Timer enabled, next initial trigger 2026-12-13 05:45 CET; activation itself did not start an import. Ansible/systemd syntax, DST transitions and unchanged existing schedule hashes verified.
- Open: First production full import and final reconciliation are in progress under the separate explicit execution authorization.
- Risks/Assumptions: Historical 05:00 jobs ended by 05:15:18, but overruns remain possible and are serialized by the shared lock. No automatic retries or kill deadlines.

### Update 2026-12-07 01:22
- Decisions: Complete the authorized Home-then-Production release and inactive KIMnet installation; preserve existing schedules and source exclusions.
- Implementation: Java Jena/oldaplib 1.2.9, API 1.2.10 and standard/OCR harvester 0.1.19 verified with unchanged final plans. Tools 1.2.6 selected on Home and available on demand on Production. Both KIMnet pilot configs reference one source and eight museum Agents; previews return two candidates and zero writes. Production SUCCESS/FAILURE tests submitted; user confirmed pilot SUCCESS delivery. Shared evidence/rollback: ../oldap-harvesters/docs/deployment-20261207-results.json.
- Open: First archive import/replay, FAILURE-test inbox confirmation and later scheduling activation.
- Risks/Assumptions: Home remains preview-only/no-mail; no shared batch directory created. Production retains shared write locking. Unrelated pending setup files/hunks are preserved.

### Update 2026-12-07 01:13
- Decisions: Install KIMnet independently of import and timer activation, retaining the installed Jena configuration and source-owned email runner.
- Implementation: Added private atomic first-use installation, explicit source/Agent references, immutable image overlay, pilot/full launcher, complete-run overlap locking and shared maintenance locking for writes. Unscheduled Home permits source-only previews without creating batch infrastructure; missing locks reject writes twice. Seven offline tests and independent review pass.
- Open: Host installation/preview receipts, production mail acceptance and separately authorized imports/scheduling.
- Risks/Assumptions: Home remains without email or write readiness. Existing setup changes are preserved; installation never overwrites configuration or starts a job.

### Update 2026-12-01 23:15
- Decisions: Deploy FasnachtsPage 0.1.61 with the existing production API relay. Introduce the six server-only front-end SMTP variables through a dedicated Compose overlay.
- Implementation: Applied the reviewed image and overlay together under maintenance locks, checking the effective configuration against the API SMTP settings. Only fasnachts-page restarted. Selected and previous images are in releases/production-fasnacht-0.1.61{,-rollback}.json.
- Open: None for the deployment. SMTP receipt is verified separately by the application operator.
- Risks/Assumptions: All seven peer containers retained their IDs. The final plan is current. Full image, overlay and selector rollback files are in /opt/oldap/compose/routine-update-20261201T221515896830Z on production.

### Update 2026-12-01 23:00
- Decisions: Reuse the configured OLDAP SMTP relay for workshop enquiries from the FasnachtsPage server.
- Implementation: Forwarded the six private relay settings to the frontend Node service.
- Open: Apply the environment configuration when rolling out the workshop form; an image-only selection does not update an installed Compose file.
- Risks/Assumptions: Each environment needs a reachable relay and an authorised sender.

### Update 2026-11-27 15:10
- Decisions: Promote the Home-tested artifacts through the production maintenance workflow and align the default image selection.
- Implementation: Verified actual Jena build and application digests, the affected staging folder, browser error handling, archive counts and search. The final release plan is current; rollback selections and receipts are documented in docs/production-update-20261127.md.
- Open: None for this deployment.
- Risks/Assumptions: First lock claim met an active recovery check, before draining. Verified normal operation and retried with fresh coordination. Production uses tools on demand.

### Update 2026-11-27 14:35
- Decisions: Deploy the coordinated release to Home through the full Jena service and application updater.
- Implementation: Selected Jena 1.2.6, API 1.2.7, tools 1.2.4, harvesters 0.1.18 and FasnachtsPage 0.1.57. Home inventory, error/retry browser checks, fulltext, archive counters, native OCR and final plan passed. See docs/home-update-20261127.md.
- Open: Production promotion is a separate step.
- Risks/Assumptions: Live staging inventory used the Home service account. The browser error test injected HTTP responses in an isolated browser session.

### Update 2026-11-25 23:41
- Decisions: Deploy the exact production-accepted FasnachtsPage 0.1.56 image to Home after user authorization; no rebuild.
- Implementation: Runtime app 0.1.56 / guilib 0.0.28, API/Jena health, unchanged seven peers, Chromium/WebKit viewport and injected-403 tests, and final unchanged plan pass. Recorded Home selection, previous 0.1.54 rollback and sanitized receipt.
- Open: None for Home deployment; existing browser tabs need a reload.
- Risks/Assumptions: Only the Home frontend was recreated. No production/media changes, archive writes or schedule changes.

### Update 2026-11-25 23:34
- Decisions: Deploy the user-authorized FasnachtsPage patch 0.1.56 to production, retaining the earlier media-policy fix.
- Implementation: Published/accepted multiarch image 8a3807ddab7e includes oldap-guilib 0.0.28. Runtime versions, unchanged seven peers, Chromium/WebKit viewport and injected-403 tests, and final unchanged plan pass. Recorded rollback and sanitized receipt; advanced only the default frontend image.
- Open: None for this release/deployment; old browser tabs need a reload to use the new frontend.
- Risks/Assumptions: No archive writes, backend/media service updates or Home deployment. Original aged named-user Safari session is not represented by the automated public browser session.

### Update 2026-11-25 23:06
- Decisions: Deploy the authorized story-image fixes only to production: FasnachtsPage 0.1.55 and the supported external SIPI OLDAP policy.
- Implementation: Immutable frontend 48d687e1ba54 active; mounted policy 2251cd464871 active on SIPI 1.0.3. Health, unchanged peers, 16 immediate token probes, invalid-token denial, Chromium/WebKit 403 recovery and final unchanged plan pass. Recorded selections, rollback and sanitized receipt; reconciled only the default frontend selection.
- Open: Existing WebKit ResizeObserver warning remains; original aged named-user Safari session not exercised.
- Risks/Assumptions: Only frontend/imageserver recreated. No data writes, Home changes or image-cache deletion. Keep external policy selected until a bundled release includes it.

### Update 2026-11-25 22:36
- Decisions: Deploy Home-accepted API 1.2.6, harvester 0.1.17 and Jena service 1.2.5/Fuseki 6.3.0 to production; preserve current frontends and absent tools service.
- Implementation: Applied verified service/image selections under the existing production maintenance lock and two-host drain. API/fulltext/browser checks and final unchanged plan pass; rollback selections and sanitized receipt recorded in docs/production-update-20261125*.
- Open: None for deployment; no imports requested or started.
- Risks/Assumptions: No RDF/ontology writes. Maintenance released, recovery resumed, backup/harvest schedules preserved. OCR fingerprint changes cause future re-extraction. Unrelated working-tree changes retained.

### Update 2026-11-25 15:00
- Decisions: Update Home only to API 1.2.6, harvester 0.1.17 and Jena service 1.2.5/Fuseki 6.3.0; retain current tools/frontends.
- Implementation: Published accepted API images, verified equivalent service artifact, applied coordinated two-host service and image update. 41 deployment tests, native AMD64 OCR, API health/fulltext, browser smoke and final unchanged plan pass. Added exact selection, rollback manifests and sanitized deployment receipt.
- Open: No deployment tasks; production unchanged.
- Risks/Assumptions: No imports or RDF/ontology writes. Updated OCR fingerprints cause future re-extraction. All unrelated pending setup changes preserved.

### Update 2026-11-20 00:29
- Decisions: Deploy production-accepted API/identity 1.2.4 and on-demand tools 1.2.3 to home, both with oldaplib 1.2.3.
- Implementation: Added explicit selection, rollback and receipt. Only API/identity containers changed.
- Open: None for this deployment.
- Risks/Assumptions: Health, public/authenticated archive/fulltext and tools metadata checks pass; final plan has no changes. No business-data writes or production changes. See docs/patch-home-1.2.4.md.

### Update 2026-11-20 00:21
- Decisions: Published coordinated oldaplib/tools 1.2.3 and API 1.2.4; deployed accepted API/identity to production only. No migration or home update.
- Implementation: Git source/tags pushed; PyPI hashes verified; AMD64/ARM64 images published by immutable digest. Recorded release/deployment evidence in docs/patch-production-1.2.4-results.json.
- Open: None for this release. Tools is not installed on production; its image is available for explicit use.
- Risks/Assumptions: 68 wheel tests, 36 API tests, 201 tools tests and 126 installed tests per architecture pass, plus subtests and packaged Jena checks. Live archive/fulltext/TGB checks pass; final deployment plan has no changes. No business-data writes.

### Update 2026-11-19 23:52
- Decisions: Apply the authorized frontend-only 0.2.10 production release using its immutable digest.
- Implementation: Added partial release/rollback selections and receipt; current.json app selection updated. Shared updater replaced only oldap-app; seven sibling containers retained. No home update or data migration.
- Open: Authenticated interactive acceptance remains with the user; no live content writes performed.
- Risks/Assumptions: Both image architectures, public browser/HTTP, API/Jena health and final no-change plan pass. Evidence and rollback: docs/oldap-app-0.2.10-release.md.

### Update 2026-11-19 23:34
- Decisions: Promote home-accepted API/identity 1.2.3 with oldaplib 1.2.2 to production. Tools is not installed; no provisioning or harvester release needed.
- Implementation: Added production selection, exact rollback selection and receipt; existing routine updater replaced only API/identity containers.
- Open: None for this deployment.
- Risks/Assumptions: Health, public/authenticated archive and fulltext checks pass; final plan has no changes. No business-data writes, migrations or frontend/infrastructure changes. See docs/patch-production-1.2.3.md.

### Update 2026-11-19 23:31
- Decisions: Deploy published API/identity 1.2.3 and on-demand tools 1.2.2 to home only; both include oldaplib 1.2.2. Harvester test changes require no runtime release.
- Implementation: Added explicit home selection, exact prior-image rollback selection and deployment receipt. Existing routine updater changed only API/identity containers.
- Open: Production promotion remains separate.
- Risks/Assumptions: 20 updater tests and live public/authenticated archive/fulltext checks pass; final plan has no changes. No business-data writes or infrastructure/frontend changes. See docs/patch-home-1.2.3.md.

### Update 2026-11-16 00:13
- Decisions: Promote only the authorized API 1.2.2 and frontend 0.1.52, using exact home-tested immutable images; retain database and unrelated services.
- Implementation: Routine production plan/apply with private rollback backup; API/identity/frontend replaced. Added scoped release/rollback selections and deployment evidence. Setup default harvester refs reconciled to already-installed images without deployment.
- Open: No requested deployment work remains; production write/restore acceptance was intentionally not performed.
- Risks/Assumptions: Twenty updater tests, readiness, HTTP/version, actual authenticated archive workflow and desktop/mobile public checks pass. Public/authenticated placement counts and history-read checks pass. Five other running container IDs unchanged, no data migration or content writes. Final scoped plan has no changes; exact rollback in setup deployment documentation.

### Update 2026-11-15 23:59
- Decisions: Completed authorized frontend patch release and home-only deployment; preserved existing image tags and unrelated services.
- Implementation: Pushed source/tag v0.1.52, published tested AMD64/ARM64 images at index 3c355e580544, activated only fasnachts-page through the routine updater. Added release receipt and rollback documentation.
- Open: No requested frontend release work remains. Production promotion is outside this release.
- Risks/Assumptions: Both image/browser checks and real home read-only acceptance pass with no writes/JS errors; runtime 0.1.52, API 1.2.2, seven sibling IDs unchanged, final plan unchanged. Known lint/typecheck baselines remain documented.

### Update 2026-11-15 23:38
- Decisions: Owner authorized API-only 1.2.2 Docker release and home deployment; retain unrelated setup edits and production selections.
- Implementation: Added releases/home-1.2.2.json selecting verified digest aff1d3dd2a13; routine preview/apply/final plan passed. Only API/identity changed; six other container IDs retained. Added deployment receipt and rollback documentation.
- Open: No requested home deployment work remains. Frontend release is separate.
- Risks/Assumptions: API/library report 1.2.2/1.2.1. Public/configured-account placement checks each verify 20 media and three entry totals; 255-medium request ~0.15s. Health/archive HTTPS pass, no business-data writes. Existing setup changes were not committed as part of API publication.

### Update 2026-11-15 00:31
- Decisions: Completed owner-authorized production promotion of home-accepted patch 1.2.1.
- Implementation: Updated API/identity through shared locked updater; recorded versions, HTTP/search checks and rollback. Added production-1.2.1 selection and changed only API/tools entries in current.json.
- Open: No requested production deployment work remains. Tools service is absent; no provisioning performed.
- Risks/Assumptions: Six sibling containers unchanged; no migration or live business-data write acceptance. Media/batch services unchanged; unrelated working-tree edits preserved.

### Update 2026-11-15 00:19
- Decisions: Completed owner-authorized full home promotion of published core patch 1.2.1; retain unrelated applications and production.
- Implementation: Added immutable home-1.2.1 selection; shared updater replaced API/identity and updated on-demand tools. Recorded versions, unchanged sibling IDs, HTTP/search acceptance and rollback in docs/patch-home-1.2.1.md and receipt.
- Open: No requested home deployment work remains; future home updates must use the new explicit selection.
- Risks/Assumptions: No database migration required or business-data write acceptance performed. Jena 1.1.0 retained; final plan has no changes. Existing unrelated working-tree changes preserved.

### Update 2026-11-14 23:25
- Decisions: Owner-authorized production promotion of the home-tested reification 1.2.0 release completed.
- Implementation: Deployed exact API/identity images through shared updater; added nine ontology triples under batch/recovery locks with before-graph and rollback. Updated production and current API/tools release selections; retained unrelated selections and pending setup edits.
- Open: No requested deployment work remains. Tools is not installed as a service in production; no provisioning was performed.
- Risks/Assumptions: Public health/status/Fasnacht, runtime versions/imports and ontology readback pass; six sibling container IDs unchanged. No production business-data write acceptance. See docs/reification-production-1.2.0.md and receipt.

### Update 2026-11-14 19:29
- Decisions: Owner-authorized 1.2.0 home rollout complete; production selection and unrelated pending setup edits preserved.
- Implementation: Added immutable releases/home-1.2.0.json; deployed accepted API/identity images and future tools pin through shared updater. Added nine oldap:onto triples under recovery lock, retaining before-graph and additive rollback. Documented full digests and acceptance.
- Open: Use explicit home-1.2.0 selection for future home updates. No deployment work remains for this request.
- Risks/Assumptions: API/library 1.2.0, public HTTP and ontology readback pass; six sibling containers unchanged. Jena remains 1.1.0; production and other pending setup work untouched. No live business-data write acceptance.

### Update 2026-11-11 17:58
- Decisions: Fix delegated media connection configuration rather than increasing sudo timeouts.
- Implementation: Added explicit media inventory hosts outside the API target group; home pins sudo.ws/Python, production pins Python. Added inventory regression and deployment troubleshooting documentation.
- Open: Owner may retry the deployment after connection validation; no deployment performed by this fix.
- Risks/Assumptions: Reported failure occurred at media inventory before maintenance. Inventory regression passes; real delegated home-to-media Ansible id check returns UID 0 with changed=0, no timeout or interpreter warning. Normal production sudo retained.

### Update 2026-11-11 17:50
- Decisions: Prepare equivalent full-release commands for oldap.org, sharing verified artifacts and orchestration with home; no server operations.
- Implementation: Added plan-release-vm/deploy-release-vm defaults and production selection; shared release play with fixed target peers/roots; reused persistent production backup/harvester lock. Consolidated installs select an immutable mount-only Compose override, retaining base files and rollback. Home compatibility wrapper retained.
- Open: Remote previews and deployments remain owner-triggered; scheduled home stays unsupported.
- Risks/Assumptions: Two-phase backward-compatible service/application release. Incomplete production recovery retains the coordination lock. 48 local tests and 12 subtests pass, including real Compose, both Make targets, Ansible failure paths and lock regressions. Syntax/host-selection checks pass; no live validation or deployment.

### Update 2026-11-11 17:41
- Decisions: Make the two full-home release commands work without exported paths.
- Implementation: Added target-specific 1.1.0 path defaults, removed the explicit-variable-origin guard, and updated operator instructions. Command-line overrides remain supported.
- Open: Remote plan/deployment remain owner-triggered.
- Risks/Assumptions: The prepared local service artifact must remain at its documented path. Existing file/hash checks remain; other Make targets retain their defaults. No deployment.

### Update 2026-11-11 17:36
- Decisions: Prepare a separate home-only, two-phase release command; no remote deployment. Keep image-only targets unchanged and reject scheduled layouts for service replacement.
- Implementation: Added complete service hash manifest and release selection, read-only plan, guarded mount-only switch/rollback, recovery-maintenance exclusion, and existing two-host drain/start orchestration. Shared ingress reopening allows readiness checks before public access. Documented commands and partial-failure semantics.
- Open: First remote plan and deployment remain owner-triggered; production/scheduled service updates are outside this workflow.
- Risks/Assumptions: Jena 1.1.0 is backward-compatible with the preceding service/data format. No data migration or automatic database restore. 45 local tests and 21 subtests pass, including artifact/real Compose validation and Ansible activation/rollback paths; syntax checks pass. See docs/home-service-release.md. Existing unrelated setup edits are retained.

### Update 2026-11-11 16:07
- Decisions: Owner-authorized production promotion of the exact home-tested image and ontology patch; Jena/Fuseki only, no additional SHACL or feature-validation campaign.
- Implementation: Activated digest 9064a52835c3cdf4f4963a58c71c32b81ab960c2a87902a726cc2b5e08e8c5a0 (library/API 1.0.1+jena.rc1.f4621e4dee0b). Added 21 history-definition triples under installed batch/recovery locks, preserving the original ontology and additive rollback. Updated setup's current API selection and production evidence.
- Open: Frontend admin integration remains separate. Tools/harvester library pins are unchanged; no new stable package release or Git publication requested.
- Risks/Assumptions: Installed source hashes match home; API/Jena health and Fasnacht HTTP 200 pass. Only API/identity restarted; six other container IDs unchanged. No production business-data write tests. Compose rollback: /opt/oldap/compose/routine-update-20261111T150600672366Z; ontology recovery is documented in setup docs/property-history-production-20261111.md.

### Update 2026-11-11 14:56
- Decisions: Owner-authorized home-only deployment and OLDAP ontology addition; Jena/Fuseki only, no new SHACL validation campaign.
- Implementation: Published/activated library/API candidate 1.0.1+jena.rc1.f4621e4dee0b (multiarch digest 9064a52835c3cdf4f4963a58c71c32b81ab960c2a87902a726cc2b5e08e8c5a0). Added 21 triples across seven history subjects; preserved existing ontology/data. Saved ontology and Compose rollback artifacts; recorded the home-only release selection.
- Open: Frontend admin integration and any stable/production promotion remain separate. Use the explicit home release file to avoid reverting to the previous API. Tools/harvester pins retain their prior libraries.
- Risks/Assumptions: Existing isolated image-publication gate passed on both architectures. Exact installed source hashes and public readiness pass; only API/identity container IDs changed. No home business-data writes, frontend changes or additional SHACL tests. Recovery: setup docs/property-history-home-20261111.md.

### Update 2026-11-11 00:52
- Decisions: Treat the missing office notification separately from backup integrity; do not repeat the completed snapshot.
- Implementation: Verified November 10 receipt and successful scheduled job. Replaced asynchronous BSD mail wrapper with synchronous sendmail submission; added failure/timeout tests (8 receiver tests pass). Installed on office Mac with prior script retained. Two authorized notification-only launchd jobs exited 0, queue emptied, owner confirmed both messages; test jobs unloaded.
- Open: Observe next scheduled SUCCESS delivery. Exact historical child termination was not captured; process-lifetime race is the evidence-supported cause.
- Risks/Assumptions: Queue acceptance is not final inbox delivery. No snapshot, pruning, schedule modification or production interruption performed.

### Update 2026-11-10 23:41
- Decisions: Default to the last successful production snapshot; fresh snapshots require an explicit separate action. Replace development RDF only, preserving target configuration and media.
- Implementation: Added verified SSH fetch, safe extraction, source profiles, local/home plans and controlled reset, retained RDF/Redis rollback, Make commands and operator documentation. 13 tests, isolated fixture query and home preview pass; actual production snapshot fetched/prepared and local compatibility plan passes.
- Open: Real target reset and application acceptance; home rollback remains an operator-controlled shared maintenance sequence.
- Risks/Assumptions: No pending media jobs; compatible application releases. Home wrapper refuses scheduled environments. Full source archives contain private data/secrets; crash-interrupted switches require receipt/directory inspection. No active target or production data changed.

### Update 2026-11-10 22:49
- Decisions: Align home with the production-accepted oldap-app 0.2.9 artifact.
- Implementation: App-only preview/apply passed; runtime version and home API origins verified, HTTP/API health and browser shell pass. Seven sibling container IDs retained; home rollback digest/directory recorded.
- Open: Broader oldap-app functional review remains separate; authenticated edits/uploads not repeated.
- Risks/Assumptions: No rebuild, database changes or other service restart.

### Update 2026-11-10 22:42
- Decisions: Deploy the owner-accepted current oldap-app as 0.2.9; retain wider functional defects as separate work.
- Implementation: Added immutable app-only release selection/current pin. AMD64/ARM64 local startup/version/HTML checks pass; production scoped apply, HTTP/API health and browser shell pass, seven sibling IDs retained. Documented exact rollback.
- Open: Home deployment after VPN shutdown; broader product review and live authenticated workflow acceptance.
- Risks/Assumptions: No database/API migration or restart; existing source test acceptance is not full product acceptance. Only versioned image tag published.

### Update 2026-11-10 19:21
- Decisions: Promote the home-accepted SALSAH 0.0.3 digest to production without rebuilding or updating other components.
- Implementation: Shared updater preview/apply passed; only SALSAH replaced, seven sibling identities retained. Runtime version/origins, container health, public SALSAH/API health and browser login page pass. Recorded exact rollback directory in docs/salsah-0.0.3-release.md.
- Open: Optional user functional acceptance; authenticated edits/uploads were not repeated.
- Risks/Assumptions: Initial busy-lock refusal made no changes; lock inventory showed release before the successful retry. No lock bypass, API/database restart or migration.

### Update 2026-11-10 17:08
- Decisions: Publish SALSAH 0.0.3 once and deploy its immutable digest through the shared Jena application updater, selecting only SALSAH.
- Implementation: Added dedicated release selection and current-release pin; documented AMD64/ARM64 acceptance and successful home rollout with exact rollback reference. Home health/browser login pass; seven sibling container identities retained.
- Open: Production rollout once Uni VPN is available.
- Risks/Assumptions: No API/database/media restart or data migration. Live write/upload checks are not part of this release acceptance; existing source tests and local read-only Jena API checks passed.

### Update 2026-11-10 15:40
- Decisions: Record completion of the sibling native Jena workflow without changing remote deployment.
- Implementation: Updated master context to point to oldap-api local Jena service documentation; the identity worker reuses this repository's existing entry point.
- Open: Remaining OLDAP-Jena active-path audit before archive; no production changes.
- Risks/Assumptions: Separate November 8 home snapshot and private local credentials; full native lifecycle/read acceptance recorded by oldap-api.

### Update 2026-11-10 15:22
- Decisions: Reuse the reviewed Jena image pipeline for normal OLDAP development; separate prepare/build/accept/publish from deployment and local native service installation.
- Implementation: Added shared image Make targets and single-component bundles; stable application/library versions can differ within the declared library constraint. Preserved immutable context/acceptance and existing-tag refusal. Added Make routing and dependency-range regressions; documented the release workflow.
- Open: Local native Jena service configuration and data source; current services controls still target the old GraphDB installation. No publication or remote deployment requested in this step.
- Risks/Assumptions: Candidate builds may resolve newer third-party dependencies unless IMAGE_CONSTRAINTS is supplied; never promote without image acceptance. 43 focused tests and real AMD64/ARM64 image builds plus isolated Jena transaction/persistence/network acceptance pass. See setup docs/image-build-workflow.md.

### Update 2026-11-10 14:40
- Decisions: Accept shared routine updates on home; require only genuinely installed coordination locks while failing closed for damaged scheduling installations.
- Implementation: Added installed-lock selection and two regression tests; documented initial safe refusal, successful API/identity/frontend update, future-job image pins and unchanged replay. Updated stable context and operator runbook.
- Open: Live rollback rehearsal and production use of the shared workflow; general image-build and local API service commands remain separate work.
- Risks/Assumptions: 31 focused tests pass (fault-injected mail/import output is simulated). Home replay reports changed=0 and all eight running container identities/images/states match. API/archive HTTPS and browser archive/detail reads pass. No import, upload, data-write test or production change. Manual home snapshots remain single-operator operations.

### Update 2026-11-10 14:27
- Decisions: Use one explicit image-only update path for both installed Jena layouts; preserve provisioning/migration and local service control as separate workflows.
- Implementation: Added shared Python operator/Ansible entry point, digest release selection, preview/deploy Make targets and compatibility wrapper. Retain installed config through small image overrides; serialize existing locks, validate non-image equivalence, couple API/identity, avoid starting batches/tools, and retain private rollback files. Updated runbook and README; reject ignored legacy version overrides.
- Open: Home preview/no-change/update/rollback acceptance before production use. Restore general image-build targets and local API services separately. No remote operation in this implementation.
- Risks/Assumptions: 29 focused tests pass, including real Compose parsing and secret-free preview CLI, both layouts, Make routing/paths with spaces, lock refusal, registry failure, activation rollback and no-op replay. Both playbooks pass syntax validation. Runtime/container behavior is simulated except local Compose parsing; no live OCR/import or home acceptance claimed. Requires existing maintenance/recovery locks and the installed namespace/identity boundary.

### Update 2026-11-10 14:12
- Decisions: Consolidate setup into OLDAP/main without changing deployment behavior or running services.
- Implementation: Backed up both Git histories and working changes; compared all old local edits against Jena. Old additions are identical or superseded, with log entries and test cases retained. Checkpointed existing proxy/client-update/acceptance fixes and evidence; documented reconciliation and remaining workflow work.
- Open: Unified Jena routine updates, Make release/deploy targets, local Jena service controls and home acceptance remain separate steps. Retain both clones and safety archives.
- Risks/Assumptions: 15 focused tests and Ansible syntax validation pass; no real imports or mail delivery. New JSON evidence validates and whitespace checks pass. Old local edits are preserved as setup-consolidation-20261110-superseded-local, not replayed over their newer counterparts. This commit records existing operational code; no remote deployment or runtime configuration changes.

### Update 2026-11-10 00:22
- Decisions: Owner-authorized Docker publication and production promotion of API/library 1.0.1; preserve existing tags, namespace and other services.
- Implementation: Published accepted AMD64/ARM64 IDs and multiarch digest 7fed616c31b8c298d02778e807bb0713746f0f21cb722662548796d9a573070a. Scoped maintenance-locked rollout replaced API/identity only; saved Compose before-api-1.0.1-20261110T002006. Readiness/auth/media/search checks pass. Browser comparison: text 1845→1500 ms, year 1621→1324, image 1934→1478, detail 2387→2289; three repeats, equal visible content, 231 successful API responses.
- Open: Routine observation and user acceptance; live measurements are small warm samples, not load-test guarantees.
- Risks/Assumptions: No RDF migration, real upload or data-write test in this rollout. Rollback uses retained Compose/images; maintenance lock released. Detailed evidence retained in the 20261110-performance-1.0.1 release directory.

### Update 2026-11-09 23:51
- Decisions: Owner-authorized production release of FasnachtsPage 0.1.50 and promotion of the tested API proxy keepalive correction; keep API/identity v1.0.0 and all other service images unchanged.
- Implementation: Accepted/published source f80d6f7f5d6b, digest 691e6730e0f5; replaced only frontend with guarded image-only rollback. Validated/reloaded only API transports to keepalive 1s. Saved Compose before-fasnacht-0.1.50-20261109T234719 and Caddyfile before-fasnacht-0.1.50-20261109T233805. Live source/version/API origin verified.
- Open: Normal observation; API/library performance candidate promotion remains separate. See docs/fasnacht-0.1.50-production-20261109.md and results for provenance/rollback.
- Risks/Assumptions: 552 comparison responses without errors; visible content equal, filter medians 3498 -> 1990 / 3797 -> 1656 / 4163 -> 1925 ms. Unchanged detail control 2058 -> 2424 ms; small samples, no detail gain claim. Direct desktop/mobile refresh/object/story/version and TLS checks pass. No Caddy 5xx since correction through 22:50 UTC. Initial assertion syntax failure caused no frontend mutation; corrected guarded rollout passed. No RDF/media changes.

### Update 2026-11-09 23:29
- Decisions: Publish only the source-addressed Fasnacht metadata candidate and activate it on home; production and other components unchanged.
- Implementation: Froze 418 files (ca38b05dc7f7), built/accepted AMD64 and published digest 70a5b4ab750a. Guarded old image, saved .env.before-archive-metadata-20261109T232611 and replaced only fasnachts-page; all seven other container identities/images unchanged. Scoped rollback prepared, unused.
- Open: User acceptance on home; any production promotion remains separate. See docs/archive-metadata-home-20261109.md and results.
- Risks/Assumptions: Three matched samples/action: text 1663 -> 905 ms, year 1296 -> 782, image 1445 -> 856; ten fewer requests, displayed content equal. 552 comparison API responses without errors; named/public/mobile and direct archive/object/story smoke pass. No Caddy 5xx since 22:02 UTC fix through 22:28 UTC; short warm observations, not production percentiles. Old image retained; no data changes.

### Update 2026-11-09 23:15
- Decisions: Retire Caddy API upstream idle connections before Gunicorn's 2-second default; avoid retrying arbitrary POST requests.
- Implementation: Added 1s keepalive to canonical and legacy API proxy templates (including SALSAH alias). Narrow validated in-place home patch and Caddy reload; live transport JSON confirms 1s. No container restarts or production change. Saved Caddyfile.before-keepalive-20261109T230246.
- Open: Observe normal operation and promote the template change during a separately scoped production deployment. Separate mobile-media lifecycle credential log noise remains.
- Risks/Assumptions: Reset/broken-pipe logs and timeout mismatch support diagnosis; no API OOM/restarts/timeouts observed. 552 final comparison responses and post-reload Caddy logs through 22:13 UTC have no 5xx; not a long-duration guarantee. 14 deployment tests pass. See docs/caddy-api-keepalive-20261109.md.

### Update 2026-11-09 22:33
- Decisions: Align home FasnachtsPage with the exact accepted production image, preserving the API performance candidate for comparison.
- Implementation: Activated digest f8e1e718f558; only frontend container changed. Five fresh browser samples per phase: overview median 2721 -> 1635 ms, object 1628 -> 784 ms; overview searches 18 -> 9. Desktop/mobile smoke and single route mount pass, no JS/API errors or production API requests.
- Open: User acceptance and separate decision on production API/library promotion. Evidence: docs/home-frontend-alignment-20261109.md.
- Risks/Assumptions: Warm local browser samples, not a load test. Same already-built image; no source rebuild, publication or production change. Restore only the frontend image key for rollback, preserving later settings.

### Update 2026-11-09 22:21
- Decisions: Publish isolated candidate images and verify on home only; keep production/stable tags and namespace owner unchanged.
- Implementation: API/Tools 40e6a2f777e3 accepted on AMD64/ARM64; dependency parity and 29 installed API tests per architecture pass. Home API/identity replaced; 27 live checks, 18 complete response comparisons and desktop/mobile smoke pass. Date medians public 1010 -> 653 ms, admin 2063 -> 786 ms. Setup adds recovery-lock/rollback protection and permits retired GraphDB absence in its checker.
- Open: Home frontend retains duplicate searches; browser median ~2.7 s unchanged within noise. Review frontend alignment and user acceptance before any production rollout. Evidence: docs/archive-performance-home-20261109.md.
- Risks/Assumptions: Candidate snapshots include uncommitted source; no Git/PyPI release. Read-only home checks plus isolated packaged transactions, not live imports/writes. Known taxonomy alias normalized only for semantic comparison; retained rollback environment needs no RDF restore.

### Update 2026-11-09 18:17
- Decisions: Complete the approved final release; preserve existing tags and database namespace.
- Implementation: Published exact core 1.0.0 wheels/images and app 0.2.8, mainline commits/tags; scoped production activation changes only API, identity and app. Evidence in oldap-setup/docs/oldap-1.0.0-release-results.json.
- Open: Observe routine operations; retain accepted Zod 3 finding and intermittent browser timeout observation. Home unchanged.
- Risks/Assumptions: Real service and both-architecture integration checks pass; public desktop/mobile repeat passes. Read-only production smoke does not cover authenticated writes/uploads; old Compose/images retained for rollback.

### Update 2026-11-09 18:02
- Decisions: Owner-approved final core 1.0.0 plus app 0.2.8; retain independent versions and accepted Zod 3 risk. Keep the byte-identical running Java service/namespace untouched.
- Implementation: Added explicit final release mode with clean-source/stable-version requirements, real final wheels, immutable v-tags and existing-tag protection; retain accepted third-party constraints inside hashed contexts. Frontend freezer reads package version. Prepare playbook accepts final service metadata. Twelve release/lock tests pass; source finalization committed in core/app.
- Open: Final clean builds, packaged acceptance, exact-wheel PyPI publication, immutable image publication, production rollout and release tags/results.
- Risks/Assumptions: RC publication path remains unchanged. No live deployment yet; production uses consolidated Compose and needs scoped image replacement rather than home-only playbooks.

### Update 2026-11-09 17:36
- Decisions: Close the coordinated mainline integration after verifying all remote refs; retain migration branches and original GraphDB checkouts.
- Implementation: All nine exact primary merge IDs, migration tips and peeled pre-jena-merge-20261109 tags verified by ls-remote. Working trees clean. Setup merge b0fa78e5ebcc744225c06eda8e92b0ebfab32036; completion evidence recorded in docs/jena-mainline-merge-20261109.json.
- Open: Final 1.0.0 artifact publication and oldap-app dependency-alert triage remain separate work.
- Risks/Assumptions: No application or production change. Local historical primary branches/worktrees were not reset; remote primary branches now contain Jena.

### Update 2026-11-09 17:35
- Decisions: Merge all nine accepted Jena histories into primary branches without changing deployment or RC version metadata; preserve prior primary refs with annotated pre-jena-merge-20261109 tags.
- Implementation: Eight source merge commits and migration branches are published atomically per repository; setup integration follows with exact inventory. All merge trees match their documented migration tips, no source conflict. Media tests: 391 passed, 20 skipped, four subtests; Black and Poetry checks pass. Docker Hub automated-build flags false; inspected workflow/hook limitations documented.
- Open: Final remote verification after setup publication; final 1.0.0 artifact release remains separate. Triage oldap-app Dependabot report (52 alerts including two critical) separately.
- Risks/Assumptions: No cross-repository atomic Git transaction. No deployment, source implementation change or version bump. Old GraphDB worktrees retained; no claim that previous main tips equal production GraphDB provenance.

### Update 2026-11-09 17:33
- Decisions: Preserve complete migration history in main via a non-squashed merge; keep pre-jena-merge-20261109 at the previous remote primary tip. No final release/version change or deployment.
- Implementation: Refreshed origin; primary has no unique commits and merge-tree exactly matches reviewed migration a8009a39add3. Added current integration context only; runtime sources remain unchanged.
- Open: Verify coordinated remote refs and record final merge IDs in setup/docs/jena-mainline-merge-20261109.md. Final 1.0.0 artifact publication and old checkout cleanup remain separate.
- Risks/Assumptions: Existing deployed/candidate acceptance covers identical runtime trees; this is not a fresh full-system test. All nine checkouts were clean. Existing GraphDB checkouts and migration branches are retained.

### Update 2026-11-09 17:25
- Decisions: Owner-authorized publication and production-only rollout of the three reviewed frontend optimizations; retain isolated tags and exact image rollback.
- Implementation: Built AMD64 source dd316a4, startup verified, published jena-0.1.49-rc1-31da5ef618c6-amd64 (digest f8e1e718…9e0b41); replaced only FasnachtsPage in consolidated Compose. Seven other API-host containers unchanged. Public overview 7511/7968 → 4090/4517 ms; selected detail 4824/4321 → 2334/1811 ms. Overview searches 18→9. Complete desktop/mobile smoke and screenshots pass.
- Open: Monitor real use and previously observed intermittent upstream failures; first extra media smoke timed out, independent diagnosis and complete repeat passed. No authenticated write/upload tests in this rollout. Home unchanged; main merge remains separate.
- Risks/Assumptions: Two sequential public timing samples per version, not a load test. Only immutable new image tag published. Exact previous Compose retained as docker-compose.yml.before-fasnacht-performance-20261109T172105; no data migration or backend restart. See oldap-setup/docs/fasnacht-performance-rollout-20261109.md.

### Update 2026-11-09 12:03
- Decisions: Accept owner confirmation of both replacement-backup SUCCESS emails.
- Implementation: Recorded producer and office mail delivery for snapshot 20261109T104533Z-4d7208ef in the incident acceptance evidence.
- Open: Observe the next central-management and scheduled backup cycle.
- Risks/Assumptions: Confirmed delivery applies to this completed retry, not future scheduled runs.

### Update 2026-11-09 11:59
- Decisions: Owner approved immediate production interruption for the replacement backup and office verification.
- Implementation: Same systemd service completed snapshot 20261109T104533Z-4d7208ef; 204.894-second ingress stop. All 19 post-restart public checks match baseline. Complete office runner exit 0 proves Borg restored-byte checks, paired acknowledgement, retention and mail. Office key-only/agent-free access to both servers also passes; source repair retained off-host. Next timer remains 03:15, office 04:00.
- Open: Owner confirmation of both replacement SUCCESS mails; observe next central-management and scheduled cycle.
- Risks/Assumptions: No full application restore against production; archive restoration verifies bytes, complementing earlier home restore. Current secondary SSH policy is preserved but future central policy changes require host-manager coordination.

### Update 2026-11-09 11:44
- Decisions: Keep central SSH ownership intact; use its already-supported secondary authorization file and enforce ticket-independent backup authentication. Require media preflight before maintenance ownership.
- Implementation: Diagnosed 03:15 failure: central Ansible replaced primary authorized_keys at 03:03:54 and removed the backup key. Installed restricted key in authorized_keys2, forced public-key-only controller SSH, added pre-lock peer check and secondary-file snapshot coverage. Ticket-free systemd positive test and actual invalid-key negative test pass; two lock-lifetime tests and syntax checks pass. All 14 services remained running; diagnosed stale lock released safely.
- Open: Owner choice of full backup retry time, subsequent office restore and next scheduled/central management cycle.
- Risks/Assumptions: Previous SSH acceptance silently permitted Kerberos; now excluded. Secondary path is currently accepted by host policy; central management source is outside this repository. No new full snapshot has run during this repair.

### Update 2026-11-09 01:15
- Decisions: Accept owner confirmation that both real first-backup SUCCESS emails arrived.
- Implementation: Recorded delivery confirmation for production producer and office receiver in the final cutover evidence.
- Open: Observe first scheduled backup cycle and normal owner functional testing.
- Risks/Assumptions: Confirmation applies to snapshot 20261108T235609Z-1b5ca95a; it does not establish success of future scheduled runs.

### Update 2026-11-09 01:13
- Decisions: Owner authorized public Jena opening and first real backup. Activate schedules only after complete office receiver acceptance; retain frozen GraphDB data but prohibit simple post-opening rollback.
- Implementation: Public endpoints/browser and 19 API/media checks pass before/after backup. First pair 20261108T235609Z-1b5ca95a completed; 172.067-second ingress stop, encrypted office Borg streamed SHA restoration, paired receipts, retention and mail all pass (receiver exit 0). Enabled 03:15 producer, 04:00 office receiver, Sunday harvest and namespace recovery; retired legacy backup schedules without deleting archives. Shared home/production recovery installer stages production inactive; 13 recovery tests and syntax checks pass. Public probe now accepts RESTORE_API_URL.
- Open: Owner confirmation of real SUCCESS mail delivery and normal functional testing; observe first scheduled operations. Retain source/operator evidence off-host.
- Risks/Assumptions: Timing is based on ingress container state. Office LaunchAgent requires its GUI session/machine; fresh production backup verifies restored files, with full application restore previously rehearsed on home. No production crash injection or public authenticated console browser test. Post-opening writes require reconciliation before any GraphDB rollback.

### Update 2026-11-09 00:46
- Decisions: Private production migration accepted; keep public ingress/workers closed until owner opening approval. Treat backup readiness separately from the first real Jena backup.
- Implementation: Exact retained bundles activated privately; selective target Redis cleanup passed before clients. All nine gates pass, binding 14 actual images and report hashes. API baseline (30 stories/100 archive rows/10 AND matches), six models, signed-image/authentication, 48 reads at concurrency 16, official native UI/protocols, provider Jena CLI wiring and backup mount/controller checks pass. DNS now resolves. 86 production tests pass; private evidence and source rollback checkpoint retained.
- Open: Public opening approval, HTTPS/frontends/live-media checks, first real Jena backup/office restore and schedule switch. Original GraphDB and all public/media writers remain stopped under the cutover lock.
- Risks/Assumptions: Media probes used disposable processes and read-only media; no public upload/import occurred. Native probe UID corrected without changing secret permissions; startup logs separated from media JSON. Post-opening simple GraphDB rollback remains prohibited once the durable intent is written.

### Update 2026-11-09 00:37
- Decisions: Owner explicitly approved final production write pause, held source and private migration; public reopening still requires separate approval. Preserve source data and require exact encrypted off-host recovery evidence before configuration replacement.
- Implementation: Fresh two-host checkpoint 20261109-final-01 compared and held; seven office files and encrypted cutover archive restored-byte verified. Final RDF exactly matches accepted rehearsal source. Fresh conversion/corrections/model audit/persisted Jena import pass in separate target root. Added guarded offline preparation, off-host evidence gate and mount/state-checked pre-client Redis cache cleanup; private activation is in progress.
- Open: Complete nine private production gates, public DNS/TLS and explicit reopening; first real Jena backup and schedule switchover. Owner added fuseki.oldap.org DNS; propagation pending.
- Risks/Assumptions: Production is intentionally closed under cutover lock. Original GraphDB remains stopped for pre-opening rollback. Do not use source-resume after target-installing intent; use the rehearsed private rollback. Media verification uses disposable image processes without production writer mounts.

### Update 2026-11-09 00:20
- Decisions: Accept only a fresh matched publication and exact restored Borg bytes; require matching paired acknowledgements and existing Borg archive IDs before transport retirement. Keep audit metadata and all unconfirmed copies.
- Implementation: Installed office receiver/helper and inactive 04:00 plist; updated API producer's atomic latest marker. Implemented retry-safe receipts, guarded 3/2 transport retention, dedicated 30/12/24 Borg pruning and bounded mail. 83 production tests plus repeat ten backup tests pass; real disposable encrypted Borg/five-pair retention/retry/corruption/data-check acceptance passes. Both office test mails delivered, owner confirmed. Source-only operations supplement 03 retained on office Mac; all members and installed receiver script hashes verified.
- Open: First real production Jena pair/restore and coordinated schedule switch. Legacy office OldapBackup plist exists but is not loaded in checked launchd domains; cause/intent unknown and unchanged here.
- Risks/Assumptions: Production remains GraphDB. No production transport deleted or application restarted. New schedules inactive; legacy server backup timer active. Fixture uses temporary source directories and does not establish full-size performance. Office user LaunchAgent needs the intended login session and local Europe/Zurich clock.

### Update 2026-11-09 00:07
- Decisions: Record independent key custody and approved 30/12/24 Borg plus 3-server/2-office confirmed-pair retention; keep automatic deletion inactive until receipt guards are implemented and tested.
- Implementation: Verified encrypted office repository identity, protected credential file ownership/mode, fixture-only contents, successful exported-key recovery evidence and strict SSH to both source hosts. Owner confirmed Apple Passwords storage. Added receiver runbook and secret-free acceptance evidence.
- Open: Latest/freshness marker, receiver orchestration/mail, paired acknowledgements/retention, first real Jena pair and schedule switch.
- Risks/Assumptions: Synthetic fixture recovery proves key usability, not full production restore or independent reading of Apple Passwords. Production remains GraphDB; no services/schedules or historical backups changed in this checkpoint.

### Update 2026-11-08 23:56
- Decisions: Execute production snapshots autonomously on the API VM with a pinned Ansible venv, source-IP-restricted dedicated media SSH key and pinned host identity; keep new timer inactive until Jena/receiver acceptance.
- Implementation: Installed controller, shared producer, separate service/timer and bounded SUCCESS/FAILURE reporter using existing mail settings. Root Ansible modules on both hosts and GraphDB refusal before maintenance pass. Owner confirmed both notification test messages. All fourteen original application identities/start times preserved; 76 production tests pass. Final source bundle retained and SHA-verified on office Mac.
- Open: Office pull/Borg encryption/key recovery/freshness integration, first production Jena snapshot and schedule switchover after cutover acceptance.
- Risks/Assumptions: Dedicated key permits root commands from the API VM; no root SSH policy was loosened, private key never fetched. New timer disabled; existing GraphDB jobs unchanged. Production snapshots include controller key material and require protected off-host handling.

### Update 2026-11-08 23:46
- Decisions: Use repository@digest for production targets because classic Docker config IDs differ from home OCI IDs; preserve exact reviewed registry content.
- Implementation: Preloaded all core/provider/Tools images, verified registry identity/architecture and isolated CLI/library startup. Added checked repackaging and registry-aware batch generation; staged seven SHA-verified artifacts on API VM and office Mac. Full resolved source configurations and all fourteen original container/image identities match the source checkpoint; no restarts. 73 production tests pass.
- Open: Autonomous backup/controller/peer SSH/mail and receiver Borg/key/schedule integration; final held snapshot, migration and private acceptance before opening.
- Risks/Assumptions: package-registry-01/batch-registry-01 supersede earlier installation archives; original runtime/credentials unchanged. GraphDB and existing timers remain active. API Docker filesystem has about 13 GiB free after preload.

### Update 2026-11-08 23:34
- Decisions: Use explicit provider Compose selections for consolidated Jena; share one compared snapshot implementation across home/production, with explicit production lock/receiver boundaries.
- Implementation: Prepared pinned production batch supplement; preserved provider inputs/OCR limits and target identity/policy. Added production snapshot wrapper, mount-coverage guards, application/proxy state coverage, frontend/image-service drain and matching restore allowlist. Extended receiver with fixed production endpoints. Retained two private supplement archives and verified hashes on office Mac. Full updated home snapshot/source comparison/restore-header checks and Studio pull pass; 19 API checks, 14 services restored. Producer 21m49s, API ingress outage 18m (longer than earlier 11m25s; cause not isolated).
- Open: Production unattended controller/SSH/mail/timer wiring, receiver Borg/key recovery and final cutover gates remain open.
- Risks/Assumptions: No production services/schedules changed; existing core package is immutable. Production snapshot failure deliberately retains maintenance lock. Default office Python requires Xcode license; select installed Homebrew Python explicitly. No library or application API signatures changed.

### Update 2026-11-08 22:57
- Decisions: Keep production operational acceptance open; inspect production read-only before adapting jobs.
- Implementation: Recorded capacity, four matching frozen source file hashes and exact candidate image availability; documented consolidated-Compose harvester detection and home-only backup/receiver gaps.
- Open: Pinned batch overlay/backend selection, production snapshot/receiver integration, image preload, final complete source drift and private acceptance checks.
- Risks/Assumptions: File hashes cover four inputs only; capacity is point-in-time. No production service, schedule or image changed.

### Update 2026-11-08 22:45
- Decisions: Preserve production semantics outside the approved Fasnacht part-model cleanup. Inventory actual filesystem connectors for every project; do not infer indexes from RDF. Prepare a private pinned core package without production deployment.
- Implementation: Added checksum-bound model inventory/cleanup operators; removed 27 model quads with exact preservation, replay and round-trip checks. Six project models and thirteen API fields pass on a fresh persisted clone, again after selective derived-object cache cleanup. Source connector has exactly nine matching Fasnacht fields; other five projects have none. Built complete API/media/runtime archives from accepted topology and production credentials/URLs/mail/policy with fresh Jena keys and separate writable roots. Fixed input hashes, guarded home-secret fallback, validated archives/Compose/both exact Caddy images. 66 Python tests and seven Java safety cases pass. Clone stopped; eight live API-host identities/start times unchanged; immutable artifacts and evidence retained privately; all five package artifacts additionally SHA-verified on Studio.
- Open: Final production configuration drift/capacity/image preload; nine private production acceptance checks; Jena backup/harvester/receiver integration before schedule release.
- Risks/Assumptions: Core bundle excludes batch schedules and is not production opening approval. Apply operators to a new final source snapshot, never deploy rehearsal RDF. Chama legacy inverse compatibility and external vocabularies remain unchanged. Selective cache cleanup must target only the verified private Redis copy with clients stopped; preserve auth/revocation and coordination records.

### Update 2026-11-08 20:20
- Decisions: Complete both pre-opening failure cases on the authorized existing home pair, then restore normal home. Production untouched; retain safety snapshots and separate rehearsal state.
- Implementation: Fresh home pair compared/hashed. Fourteen source services and four private candidate services exercised; malformed inputs/target selectors and native outage recovered through shared production rollback. Fixed media env-file requirements, quarantined target-only selectors, and forced pinned container recreation to discard stale network IDs. Home prep uses reviewed transport keys, validated Caddy environment, same-filesystem data renames and explicit profiled services. Corrected test-only logical network collision. Final clean run needs no manual retry; both source comparisons and restored home match thirteen fields. All fourteen home images/readiness match, HTTPS checks pass, recovery maintenance released. 56 production tests and changed Ansible syntax checks pass; evidence/runbooks updated.
- Open: Final model cleanup/all-project fulltext; immutable production candidate bundles and nine private acceptance checks; Jena backup/harvester/receiver wiring before production schedule release.
- Risks/Assumptions: Config-only rollback fixtures prove recovery against untouched source state, not disaster restore or post-opening reconciliation. Home uses transport adaptations, console mail and no production schedules. Detailed evidence and retired test roots retained; production remains GraphDB.

### Update 2026-11-08 18:50
- Decisions: Owner chose temporary use of existing home VMs for the full two-host rollback probe. Preserve normal home directories and exact recovery images; keep source/candidate state separate and restore home afterward.
- Implementation: Extracted shared production rollback tasks with guarded production/home entry points. Both archives are validated before drain/restore; duplicate members refused. Added media HTTP/image-port readiness before media ingress/timer release. Added home-only preparation, start/freeze/finish workflow with durable path journaling and interrupted-copy recovery. 51 production/helper tests pass; all changed entry points pass syntax checks. Fresh home backup and production media staging are running; no source-path swap yet.
- Open: Complete fresh home archive comparison, execute partial-configuration and private-Jena failure cases on both hosts, restore and compare normal home state, record actual results.
- Risks/Assumptions: Home outage explicitly authorized; production untouched. Test transport uses home HTTP/local TLS and console mail, no backup/harvest timers. Configuration-only rollback fixtures do not prove full disaster restoration or post-opening reconciliation. Home recovery directory renames stay on their original filesystems.

### Update 2026-11-08 17:22
- Decisions: Rehearse against fresh production data in a private six-service home clone; preserve original and candidate writable state separately. Keep full production acceptance distinct from core clone acceptance.
- Implementation: Source restore/API comparison passes with verified cross-engine image identities. Converted 3,141 annotations, retained four inactive orphans, removed one approved conflicting default and reversed two hasPart assertions with whole-dataset invariants. Nine Fasnacht fulltext fields activated; Jena story/archive/permission/signed-image checks match source and both word orders return ten hits. Native outage injected; recreated GraphDB source matches baseline. Clone stopped; eight live home identities/start times unchanged. Added guarded pre-opening production rollback runner, config-only restore and image-checked recreated-container recovery. 46 production tests, eight restore tests, two image tests and isolated GNU tar exclusion probe pass.
- Open: Full two-host runner and partial-configuration failure rehearsal, final model cleanup/all-project fulltext, immutable production bundle and nine private acceptance checks, Jena backup/harvest wiring.
- Risks/Assumptions: Production still uses GraphDB. Core rehearsal excludes public ingress and batch workers; it does not prove the entire production runner. Simple rollback requires untouched source state and no target opening intent. Configuration restore excludes persistent Redis/GraphDB/media data. Rehearsal source checkpoint ownership is not suitable for a final held production boundary.

### Update 2026-11-08 16:46
- Decisions: Owner approved a coordinated production pause and excluded direct console writes. Capture resolved image-pinned Compose inputs with the paired snapshot; test source GraphDB single-word search separately from Jena's approved AND behavior.
- Implementation: Production checkpoint 20261108-rehearsal-02 compared offline, source recovered, public API 200 and timers active. Five artifacts / 22,202,230,624 bytes SHA-verified locally and on office Mac. First attempt safely recovered after an ACL mismatch in the new export helper; corrected it to use the existing recovery client and added an online preflight. Source API comparison passes. Isolated home restore preparation and cross-engine image identity handling are in progress.
- Open: Complete isolated source restore, Jena activation and post-replacement rollback; verify final deployment inputs and production backup integration.
- Risks/Assumptions: No production Jena activation. Existing source multiword search is order-dependent; this is not a migration loss. Nighttime home compaction completed (38,666,438,774 to 313,659,063 bytes). Rehearsal code is not yet accepted by a real restored application run.

### Update 2026-11-07 23:13
- Decisions: Prepare production-specific execution locally; retain home-only guards and require an isolated post-replacement rollback rehearsal before candidate activation. Separate unchanged-source resume from full rollback.
- Implementation: Added coordinated source drain/export/snapshot with exclusive maintenance ownership and failure recovery; guarded private target installation and durable pre-opening write marker. Added pinned-image/archive/path gates, explicit identity-before-API startup and installation-intent fencing. Documented commands, private inputs, boundaries and remaining rehearsal work. 31 production tests pass, including real Ansible tasks with fake Docker/systemctl and lock contention; all four new playbooks pass syntax checks.
- Open: Fresh paired source capture/off-host verification, final reviewed candidate bundles, executable post-replacement rollback and isolated end-to-end rehearsal; private/public application acceptance and Jena backup schedule integration.
- Risks/Assumptions: No server access or changes in this preparation. Local tests do not prove real two-host drain/restore. RDF export transport checks do not replace syntax/domain validation. Single operator must exclude external writers/recovery automation. Opening leaves old timers paused and cutover lock held until new operational wiring is accepted; after opening intent simple GraphDB rollback is forbidden.

### Update 2026-11-07 22:53
- Decisions: Complete the same bounded launcher repair on home after owner disabled VPN.
- Implementation: Verified previous script checksum, installed identical corrected launcher with backup, and passed both real Jena provider help checks. Production/home now use SHA-256 39db43969b5d10745f214a664e13eb69e59d3e937832d69c30753b03a6db0138.
- Open: Observe next normal production harvest and first home nighttime compaction; coordinated production snapshot/rollback rehearsal remains separate.
- Risks/Assumptions: No full imports, application restarts, timer changes or compaction invocation. Historical mail failure is unresolved causally, but all three current test messages were received.

### Update 2026-11-07 22:51
- Decisions: Fix launcher defaults without duplicating provider configuration or weakening mail permissions; retain missing provider-specific rollback inputs as an immutable supplement.
- Implementation: Resolve profiled Compose command lists privately before CLI entrypoint override. Seven existing tests plus 12 real GraphDB/Jena/provider/override combinations pass; production preimage checked, launcher atomically replaced with backup, both CLI help checks pass. OCR load/re-export and source configuration comparison pass; office receiver verifies six supplemental files / 3,946,196,607 bytes. Provider-selection regression plus four retention tests pass. Owner confirms all three diagnostic/synthetic notifications arrived.
- Open: Home launcher deployment awaits VPN switch; observe next normal scheduled import. Historical nullmailer queue failure not reproducible; current end-to-end delivery accepted. Coordinated production data/media snapshot and rollback rehearsal remain separate.
- Risks/Assumptions: No full import manually started and no service/timer restarted. Only launcher changed on production. Synthetic notification tests intercepted harvester subprocesses, not the real mail commands. Original rollback package plus supplement must be retained together.

### Update 2026-11-07 22:41
- Decisions: Diagnose production harvesting read-only; do not rerun writes or send mail during inspection.
- Implementation: November 1 logs show both CLIs reject missing --config. Real isolated Compose echo probe reproduces default-command loss with CLI --entrypoint; current Jena launcher shares the defect. Recorded independent unresolved nullmailer queue failure and current capacity/permission checks.
- Open: Fix/test scheduled and explicit argument handling across both backends; diagnose/test notifications. Supplement rollback archive with provider-overlay OCR image and external config/model inputs omitted by base-only enumeration.
- Risks/Assumptions: Existing verified package contents remain valid but batch coverage is incomplete; corrected prior claim. No production modification or rerun. Current mail health does not explain historical failure.

### Update 2026-11-07 14:45
- Decisions: Retain exact online production configuration and images now; reserve coordinated data/media snapshot and cutover for the planned maintenance workflow.
- Implementation: Eight API, three configured batch/helper and three media images saved; verified compatibility copies load/re-export with matching config hashes and rootfs layer identities. Private configuration tar comparisons pass, including separate writer credentials and office backup job. Office receiver verifies 14 files / 7,657,004,670 bytes and 0700/0600 protection. All 14 source containers retain identity/start time. Four retention failure-path tests and Ansible syntax check pass.
- Open: Fresh coordinated data/media snapshot, executable cutover adaptation and isolated rollback; first nighttime compaction and production mail acceptance. Existing production harvester failure from November 1 (exit 1) needs investigation.
- Risks/Assumptions: Legacy Docker exports have incomplete OCI indexes; original archives retained alongside verified import copies. Development-engine tests are not a clean-host application restore. No production restart, timer change, data mutation or notification sent. Office verification uses existing Homebrew Python because system Python is blocked by Xcode license acceptance.

### Update 2026-11-07 14:34
- Decisions: Prepare production cutover and rollback separately from historical home-only commands; distinguish online image/config retention from a coordinated data snapshot.
- Implementation: Added ordered production runbook with source-specific worker/coordinator handling, abort criteria and first-write boundary. Added exact running-image export/load verification with inventory-drift rejection; two failure-path tests pass.
- Open: Production SSH times out; requested VPN. Actual source image/configuration retention, batch image coverage, off-host verification and executable cutover/rollback rehearsal remain pending.
- Risks/Assumptions: No production service/configuration changes, no source snapshot or completed rollback package claimed. Local Docker load verification will use the development daemon, not a clean daemon.

### Update 2026-11-07 13:03
- Decisions: Accept candidate writes in the isolated restore clone, then activate the exact tested service and night-only compaction on home.
- Implementation: 31 real write/worker checks and 27 live checks pass. Verified stopped-source snapshot precedes service b112fc4d activation; recovery timer active, all nine clone containers stopped. Shared policy template, pre-interruption config/capacity checks, pending-intent rollback guard, and indefinite coordinated backend stop added. Nine targeted deployment/config tests pass.
- Open: Observe first live nighttime compaction duration/reclamation; production fresh-source rollback and existing SUCCESS/FAILURE email acceptance.
- Risks/Assumptions: No daytime live compaction or production changes. Local API snapshot is not a new paired external media backup. Manual Compose stop still has a finite grace period; use coordinated maintenance.

### Update 2026-11-07 12:38
- Decisions: Use the enlarged existing data disk without reformatting; activate accepted API/Tools clients while keeping the Java service unchanged.
- Implementation: Saved partition table, grew sdb1/ext4 online from 250 to 350 GiB with unchanged UUID/mount; copy-space reserve passes. Client update succeeds; 27 public/auth/media/fulltext checks pass. Old/new packaged APIs return all 30 stories identically. Diagnosed raw hash instability as keyword QName/full-IRI serialization; added optional field-specific semantic comparison with three passing tests. A 45-second observation shows zero TDB logical/allocated growth.
- Open: Real write-job acceptance and coordinated new Java service/night-maintenance rollout; production fresh-source rollback and existing email checks.
- Risks/Assumptions: Short observation does not predict long-term growth. Raw hash mismatch was investigated, not suppressed globally. No data formatting, production modification, Java restart or live compaction.

### Update 2026-11-07 12:31
- Decisions: Resume publication after owner renewed Docker Hub login; preserve all existing stable tags and the accepted artifact bytes.
- Implementation: Published exact API/Tools a30230d5b695 AMD64/ARM64 images and multiarch indexes. Protected tags match before/after. Recorded publication digests; home data disk still reports 250 GiB with ext4 on /dev/sdb1; growpart/resize2fs available.
- Open: Owner enlarges the existing Proxmox data disk; verify identity and expand Ubuntu partition/filesystem afterward. Home native acceptance and rollout remain pending.
- Risks/Assumptions: No reformatting, filesystem modification, application deployment or production change performed.

### Update 2026-11-07 12:23
- Decisions: Publish only the accepted a30230d5b695 artifacts; preserve prior images and snapshots. Request additional VM capacity rather than removing retained recovery data.
- Implementation: Home baseline passes 26 public/auth/media/fulltext checks with 30 stories; sudo access verified. Client update now pulls both immutable candidates before touching the live environment, so registry failures cannot change selected images; Ansible syntax check passes.
- Open: Docker Hub rejects first push with insufficient_scope; owner login requested. Data disk is still 250 GiB with about 64 GiB free; owner expansion requested. Resume exact candidate publication, native acceptance and rollout after these prerequisites.
- Risks/Assumptions: No image deployment, backend restart, data removal or production mutation. Registry publication failed before first candidate manifest completed; revalidate tags before retry.

### Update 2026-11-07 01:24
- Decisions: Retain exact tested maintenance candidate bytes separately from the accepted live home release; do not declare production freeze before outstanding gates pass.
- Implementation: Built API/Tools a30230d5b695 for AMD64/ARM64; imports/pip checks, 10 packaged idle-poll cases each and both packaged Jena network/replacement acceptances pass. Exported all four image IDs and copied the complete source/wheel/service/image bundle to Studio; receiver archive SHA-256/size verified. Updated release evidence and source inventory.
- Open: Publish/deploy candidate and observe home jobs/growth; resolve 12.7 GiB copy-space shortfall, rehearse production rollback and preserve/test existing production SUCCESS/FAILURE mail. Home mail intentionally excluded.
- Risks/Assumptions: New builds resolve declared dependency ranges and retain installed dependency lists; use these exact artifacts instead of rebuilding at deployment. No registry push, merge, live application restart or production change.

### Update 2026-11-07 01:23
- Decisions: Checkpoint the accumulated home backup/restore work on migration/jena; preserve it as home-only evidence rather than relabelling it production automation.
- Implementation: Retained tested snapshot producer, receiver, health/image inventory and isolated restore/write probes with their runbooks/results. Setup suite: 120 passing cases across appropriate environments, five opt-in cases skipped; four initial missing-redis environment errors pass when rerun in API venv. No private-key/literal-JWT patterns in pending sources/evidence; whitespace checks pass.
- Open: Final candidate integration/rollout and production gate 3; home compaction capacity shortfall is about 12.7 GiB. No final release freeze.
- Risks/Assumptions: This is a local source checkpoint, not publication or activation. Prior runbooks retain their bounded acceptance scopes; no home email requested.

### Update 2026-11-07 01:17
- Decisions: Retain the accepted home artifacts independently of registry tags before preparing the maintenance candidate. Owner declines home mail; production keeps existing SUCCESS/FAILURE messages to the specified university address.
- Implementation: Revalidated all 14 running image identities; streamed API/media plus Tools/standard/OCR images to private Studio archives, rehashed and loaded into development Docker with exact ID checks. Copied deployed Jena bundle and verified both JAR hashes. API/lib changes checkpointed as 776e70a/80bf0a6; new immutable candidate build started.
- Open: Candidate image acceptance/home rollout; final release freeze, production rollback artifacts and early-failure mail verification remain open with gate 3.
- Risks/Assumptions: Load test used the existing development daemon, not an empty daemon; no application restart, production mutation or notification. Existing accepted snapshots and images retained.

### Update 2026-11-07 01:09
- Decisions: Restrict growth-triggered compaction starts to a configurable night window; retain elapsed minimum interval and native completion semantics.
- Implementation: Added zone/start/end configuration, midnight-aware and DST-aware admission with a final pre-maintenance recheck; template defaults 01:00–03:00 Europe/Zurich. Native acceptance covers daytime exclusion, boundaries, summer/autumn time and midnight; 13 setup tests and all 26 packaged administration checks pass.
- Open: Coordinate the backup window, measure home duration and deploy updated artifacts; admission window is not a hard finish deadline.
- Risks/Assumptions: Active native compaction must not be interrupted at window end. No home/production activation; previous bundle evidence remains historical until superseded by this build.

### Update 2026-11-07 00:59
- Decisions: Prepare opt-in deployment controls for tested native compaction; do not enable it on old bundles or bypass capacity/recovery checks.
- Implementation: Added complete compaction policy template and prepare-time source/range checks. Twelve deployment/config tests and playbook syntax check pass. Recorded API/service acceptance and remaining rollout steps.
- Open: Build/publish updated API and Jena artifacts, verify home capacity/backup, activate and measure idle growth; finish existing production gates.
- Risks/Assumptions: Current home dataset may fail the conservative copy-space plus 20% reserve guard. No live activation, production change, image publication or backup pruning.

### Update 2026-11-07 00:38
- Decisions: Analyze before release operations; preserve replay metadata and defer application fixes/live compaction. Prefer read-only idle eligibility checks followed by transactional reselection for real work.
- Implementation: Added isolated Java diagnostics and evidence/runbook. Exact deployed service JAR: 1,000 reads add zero; empty commits add 152 MiB/2,000 receipts; aborts add 56 MiB/1,000 reservations. Stopped clone counts 272,226 quads (205,955 receipts); fresh copy verifies every quad and equal totals, reducing allocated TDB from 31,999,064 to 116,208 KiB. Identified import, three export, and mobile lifecycle empty-poll write paths. Official Jena documentation confirms copy-on-write/compaction behavior.
- Open: Implement/test read-only prechecks and concurrency reselection; measure idle and real-job behavior; rehearse complete compact/rebuild/recovery with fulltext; define capacity policy and finish release/fresh-source rollback gates.
- Risks/Assumptions: Synthetic storage experiment excludes HTTP/fulltext and cannot predict daily growth. Snapshot copy is diagnostic, not deployable; originals/backups retained. No live dataset opened by another JVM, no service restart, no application API/signature changes. Temporary diagnostic containers removed on exit.

### Update 2026-11-07 00:26
- Decisions: Resume gate 4 on home after VPN removal; verify real snapshot bytes despite unknown legacy freshness. Preserve old transfer archives while moving them off the media system disk.
- Implementation: All 14 running image IDs match the accepted snapshot; both deployed Jena JAR hashes match build metadata. Studio fully verifies API/media archive SHA-256; legacy timestamp warning remains. Health checker now continues independent integrity checks after timestamp failure and reports per-archive results; seven unit tests pass. Added sanitized live evidence and operational findings. Both old transfer archives relocated with verified source/target SHA-256; media root drops 93%→47%, archives retained. Fifteen health/receiver/image tests pass; eleven Jena source hashes match deployed build.
- Open: Image retention/export-load proof, optional harvester identities, TDB growth attribution, operating alerts and fresh-source rollback. Source inspection identifies empty job polling as a durable receipt-write path; measure before changing behavior.
- Risks/Assumptions: TDB occupies about 31 GiB physically; no proof yet of how much is due to idle polling. No application-code change, service restart, compaction, notification or schedule. Backup age cannot be inferred from legacy file mtimes.

### Update 2026-11-07 00:18
- Decisions: Prepare gate 4 without declaring a release freeze or bypassing unfinished fresh-source rollback. Preserve old manifests; do not infer freshness from filesystem timestamps.
- Implementation: Added source revision inventory and release/operations runbook. Producer records UTC completion after recovery/hashing. New explicit receiver check reports age, size/type, optional SHA-256 and free capacity with nonzero failure status. Six alarm tests plus existing backup/receiver/restore/image tests pass (27 total); Ansible syntax and whitespace checks pass.
- Open: Home API/media/Studio SSH timeouts prevent runtime revalidation and receiver execution. Pending source checkpoint review, final image/bundle retention, TDB growth analysis, producer-attempt monitoring, alert delivery and production key/schedule acceptance; gate 3 remains open.
- Risks/Assumptions: Metadata-only checking cannot detect same-size corruption; a selected valid snapshot cannot prove the latest attempt succeeded. Legacy manifests lack completion time and fail freshness checking. No deployment, pruning, notification, merge/push or automatic schedule.

### Update 2026-11-07 00:12
- Decisions: Keep fresh-source rehearsal gate open; distinguish live RDF preflight from coordinated database/media snapshot. Production maintenance requires a concrete reviewed pause/recovery sequence.
- Implementation: Verified separate production sudo on both VMs; inventoried deployed images/mounts and source coordinator coverage. Fresh native RDF-star conversion/round-trip and offline persisted import pass (23 graphs). Confirmed legacy mobile worker lacks stop support and all eight source mobile registry tables are empty. Recorded source-specific snapshot requirements and gate status.
- Open: Coordinated source snapshot; writer/job drain checks; isolated migration/API acceptance and real rollback; capacity and release/operations gates.
- Risks/Assumptions: Live registry emptiness can change; recheck after closing ingress/helper. Existing home freeze omits production writer credentials and cannot be reused blindly. Private temporary evidence is not a backup. No production service/configuration changes or schedule execution.

### Update 2026-11-07 00:01
- Decisions: Mark restored write/worker gate passed within bounded functional scope. Preserve parser isolation, normal leases and 20% disk reserve; no production or application-image changes.
- Implementation: Add opt-in ZIP workers plus internal export-only Caddy to restore preparation using recorded image IDs; preserve allowlisted parser capabilities. Add checkpointed HTTP fixture, serialized probe phases, sanitized transport errors and bounded claim-triggered SIGTERM observer. Editor create/edit/upload/ZIP import/transform/publication/replay, reader/public denials, exact ZIP bytes/range/auth, and new signed IIIF delivery pass. Active import drains in under one second and exits 0; no duplicate resources. Nine clones stopped; eight live container identities/start times unchanged; 26 live checks and eight restore tests pass. Runbook, sanitized evidence and final gates updated.
- Open: Fresh-source cutover/rollback rehearsal; explain TDB growth; freeze/pin release and finalize production backup monitoring/retention. Mobile worker and forced-crash-at-commit coverage remain outside this probe.
- Risks/Assumptions: Removed only duplicate clone incoming/api.tar after matching Studio Borg-extracted archive hash; source/Studio/Borg/restored data retained. Fixtures and two test accounts remain only in stopped clone. Initial restore capability omission and missing Caddy download route corrected; viewer fixture corrected because hasRole annotations are defaults, not existing-ACL ceilings. No public ingress, mail delivery, scheduling, merge or deployment to production.

### Update 2026-11-06 23:33
- Decisions: Full staged backup/restore integrity passes, but performance regresses; retain home_media_precopy=false as standard and explicit staging only for experiments. Proceed to remaining production gates, with TDB growth as a capacity investigation.
- Implementation: Producer 2682.55s; API/media outage 975.7/979.9s. Studio pull/Borg check/extract/hash pass; 53.98 GB inputs add 2.09 GB deduplicated data. Borg-extracted files restored into six isolated containers using recorded image IDs. All 18 restored checks match baseline; six services stopped cleanly and eight live identities/start times unchanged. Final 26 public plus 18 functional checks pass. Five restore tests, five recovery/mode methods, Linux fixture, both manifest renders and diff checks pass. Evidence/runbooks/gates updated.
- Open: Explain TDB index/archive growth (API archives 23.38→28.70→32.82 GB); restored write/worker acceptance; fresh production migration/rollback; operating policies and image retention.
- Risks/Assumptions: Observational performance comparison; no claim that pre-copy is faster. Earlier redundant API-server copies/old clone retired only after Studio re-verification; all Borg archives retained. Current clone/data retained stopped. No production changes, pruning, schedule, compaction or write-workflow rehearsal.

### Update 2026-11-06 22:58
- Decisions: Full-size staging regresses home outage (about 16m20s vs 11m25s); restore offline tar/compare as default and retain staging only behind explicit home_media_precopy=true. Finish integrity/application acceptance regardless of performance outcome.
- Implementation: Added mode selection, restored offline media tasks and method-specific manifest metadata. Eleven phase failure scenarios cover both modes; five test methods and Linux staging fixture pass. Restore now selects recorded snapshot image IDs instead of mutable tags; image selection test passes. Online archive creation continues after successful recovery and matching functional results.
- Open: Complete publication, Studio/Borg, isolated restoration and final evidence; no production migration or schedule.
- Risks/Assumptions: Two full offline checksum scans dominate staged outage on this storage. Performance comparison is observational; do not advertise the new method as faster or weaken verification to force a win.

### Update 2026-11-06 22:29
- Decisions: Execute full staged backup test 20261106-studio-staged-03, including Borg file recovery and isolated application restoration; no production changes.
- Implementation: Added explicit guarded project/root selection to restore helpers for repeatable isolated runs. Four restore boundary/comparison tests pass. Reverified both older Studio extractions against hashes and checked Borg archives; removed stopped old clone and redundant API-server working copies, retiring old ready markers. Live data unchanged; 170 GiB free. Baseline functional/public checks pass; online media pre-copy running.
- Open: Finish measured backup, Studio/Borg round-trip, new isolated application restoration, final comparison/shutdown and evidence.
- Risks/Assumptions: Prior snapshots remain accepted on Studio/in Borg; their API-server source tar copies are now retired. New staging requires additional media disk space. No timing claim until this run completes.

### Update 2026-11-06 22:24
- Decisions: Pre-copy independent media staging online, finalize with checksum/deletion handling and verify offline, then archive/compare frozen staging after recovery. Keep API snapshot behavior and fail-closed publication.
- Implementation: One media_paths list drives rsync/tar; record snapshot method in manifest. Real Linux fixture tests detect same-size/same-mtime edits, deletions, mode/xattr/hardlink/state changes and exclude resumed writes. Fixed implied-parent timestamp interference with --no-implied-dirs. Expanded Ansible failure injection; documented current production gates.
- Open: Full-size timed run and isolated restore using the new staged archive; restored write/worker acceptance; fresh-production migration/rollback rehearsal and final production operations setup.
- Risks/Assumptions: Extra complete media staging copy consumes space. Offline checksum reads remain; no speedup claimed yet. Only private Linux fixture touched on home in this step; no service restart, production change or backup schedule. Single-operator/no-concurrent-writer contract remains.

### Update 2026-11-06 13:16
- Decisions: Accept measured home snapshot 20261106-studio-timed-02 after source comparison, recovery, receiver checks and a full Borg integrity/extract/hash round-trip; retain both snapshots without pruning/scheduling.
- Implementation: Producer 887.10s; external API outage 682.44s, media 685.46s (sampling bounds documented). Hashing used 187.26s online. Studio pull 256.58s, Borg create 67.42s/check 51.93s/extract 46.71s/hash 21.02s. All final public/semantic functional checks pass. Fourteen image records preserved; 49.86 GB input adds 2.10 GB deduplicated Borg data. Evidence/runbook/context updated.
- Open: Media copy/source comparison consume about 608s offline; evaluate staged pre-copy/final synchronization with deletion and operation-state consistency. Long-term image retention and production recovery policy remain separate.
- Risks/Assumptions: Observational run, not controlled comparison with prior cache/storage state; API archive grew. HTTP health probes measure sampled reachability, not every workflow. Known QName/full-IRI serialization variation is normalized only for RDF keyword comparison. New files were restored from Borg, not opened in a second application clone. No production changes.

### Update 2026-11-06 12:43
- Decisions: Run the authorized full home-only backup rehearsal with external API/media availability sampling; retain older snapshots and do not introduce scheduling/pruning.
- Implementation: Baseline public and functional acceptance passed; capacity checked on API/media/Studio. Snapshot 20261106-studio-timed-02 is running with post-recovery hashing and image provenance. Private timing/probe logs are in /tmp/oldap-backup-timed-20261106 on the development machine.
- Open: Finish recovery/hash/publication, Studio pull/Borg/integrity/extract/hash checks, compare final API/media state and record measured durations.
- Risks/Assumptions: Home interruption explicitly authorized; production untouched. Timing is an observational full run, not a controlled benchmark against the previous cache/storage state. Keep all sources until verification succeeds.

### Update 2026-11-06 12:27
- Decisions: Move only finished-archive hashing after successful recovery; preserve offline copying/source comparison and fail-closed publication. Record actual image provenance without Docker environment secrets.
- Implementation: Updated home backup playbook, added snapshot-images.py and allowlisted images.api/media manifest metadata; receiver preserves the extra fields. Added image metadata tests and Ansible phase failure injection; real read-only inventory succeeds on eight home services. Updated backup runbook/context.
- Open: Measure a new full-size snapshot's pause; pre-copy/final-sync remains a separate consistency-sensitive optimization. Define image retention/export for unavailable registry digests.
- Risks/Assumptions: Single operator/no concurrent deployments still required. Online hashing consumes disk bandwidth. Digests identify images but do not ensure registry retention. No server restart, new snapshot, schedule or production change in this step.

### Update 2026-11-06 12:17
- Decisions: Accept isolated home recovery based on verified Borg source files, runtime isolation and matching API/media results; preserve raw story hashes plus a fixture-specific RDF identifier comparison.
- Implementation: Six restored containers passed 18 functional checks and storage/network/job isolation checks; all stopped afterward without OOM/forced kill. Eight live container identities/start times/images unchanged. Added restore runbook/evidence and four passing boundary/comparison tests; updated project context.
- Open: Shorten backup pause; include immutable image provenance with snapshots; investigate QName/full-IRI story keyword serialization; production encryption/recovery policy and broader write/worker recovery acceptance remain separate.
- Risks/Assumptions: Rehearsal used available host infrastructure and locally resolved Redis/SIPI images, not a fresh-host rebuild. Private restored data/configurations retained; no schedule or production changes. No actual upload/write workflow replayed.

### Update 2026-11-06 12:08
- Decisions: Rehearse the Borg-restored snapshot in six isolated containers on the home API VM; no live mounts, public ports, workers, email delivery or production changes. Smaller memory caps keep the test separate from performance acceptance.
- Implementation: Added guarded archive validation/extraction and Compose rebasing in scripts/prepare-home-restore.py, read-only functional comparison in scripts/check-home-restore.py, and three passing archive/mount boundary tests. Transferred Borg-extracted files from Studio; extraction in progress. Live reference functional checks pass.
- Open: Complete extraction, verify isolated network/storage/runtime boundaries, start only explicit services, compare restored API/media behavior, stop the test stack and document evidence.
- Risks/Assumptions: Redis/SIPI snapshot references are mutable tags; rehearsal resolves to locally available image IDs, with SIPI copied by the live digest. Full disaster recovery needs image provenance retained with each snapshot. Current test changes only additive home paths/images.

### Update 2026-11-06 01:10
- Decisions: Keep manual home-only unencrypted Borg operation and approved 7/4/3 retention; do not equate backup-file extraction with running application recovery.
- Implementation: Archived accepted 44.5 GB snapshot (10.575 GB deduplicated data), passed full Borg data check, extracted both tar files and manifest into a new private Studio directory, verified exact sizes/hashes and manifest equality. Creation 123.30s, integrity 45.95s, extract 45.38s, restore verification 19.21s. Preview/applied retention kept sole archive. Installed runbook copy on Studio; sanitized evidence in docs/home-borg-results.json.
- Open: Isolated Linux service/data restore and API/media comparison; shorten producer pause; production encryption and recovery information in Apple Passwords if selected. No automatic backup schedule.
- Risks/Assumptions: Home at-rest encryption intentionally disabled. Retained source and extracted test files consume additional space; no copies deleted. Production and live home services untouched. Real acceptance used instead of artificial tests for documentation/operational work.

### Update 2026-11-06 01:06
- Decisions: User approved unencrypted Borg for home only, 7 daily/4 weekly/3 monthly retention, and Apple Passwords for future encrypted-production recovery information. No automatic schedule before isolated application restoration.
- Implementation: Initialized private Studio repository and started archiving the previously verified snapshot; added docs/home-borg.md with archive, integrity, extraction and scoped retention commands. Source hashes rechecked successfully.
- Open: Complete real Borg integrity/extraction/hash acceptance and record results; shorten producer downtime and rehearse isolated Linux application restore. Production encryption still undecided.
- Risks/Assumptions: Home repository contains configuration/secrets without added at-rest encryption by explicit user choice. Retention applies only to home-* Borg archives; staging/source copies remain. No server or production changes.

### Update 2026-11-06 00:49
- Decisions: Accept home rehearsal only after source comparison, successful recovery and matching receiver hashes. Use whole-file retry for invalid partial archives; reuse only already verified complete files.
- Implementation: Published snapshot 20261106-studio-rehearsal-01; 44,536,965,120 bytes accepted on Studio with matching SHA-256. Producer took 1232.4s; final pull 225.63s. Two real interruptions never published partial sets. Five receiver tests plus five recovery/mobile tests pass; all 26 before/after live checks pass with unchanged stories. Evidence in docs/home-snapshot-pull-results.json.
- Open: Shorten offline window (full copy/compare/hash dominated); isolated application restore; Borg encryption/key recovery/retention; production capacity and concurrent-job exclusion. No schedule or production changes.
- Risks/Assumptions: Compressed delta retry was CPU-bound, so removed; full-length partial files cannot be trusted without hashes. Producer timing includes preflight/recovery, not an independently measured exact outage. Archives contain secrets and remain private, without added at-rest encryption. No restore-readiness claim yet.

### Update 2026-11-06 00:13
- Decisions: Extend the existing home-only offline snapshot with opt-in publication after successful recovery and a manually invoked Studio pull; no automatic schedule or production changes.
- Implementation: Added private receiver access and final ready.json marker; pull-home-snapshot.py validates fixed paths/identity, serializes pulls, verifies sizes/SHA-256 and atomically accepts complete sets. Four receiver failure/retry tests and five existing recovery/mobile tests pass; Ansible syntax and diff checks pass. Live rehearsal 20261106-studio-rehearsal-01 is in progress.
- Open: Record external-copy and post-recovery acceptance; Borg encryption/key recovery, retention, incremental media design and isolated application restore.
- Risks/Assumptions: Single operator/no external writers; full tar transfer contains secrets and stays private but is not additionally encrypted at rest. Archives immutable by convention; no production scheduling claim. Existing default Python lacked PyYAML; recovery tests passed under Ansible's Python environment.

### Update 2026-11-06 00:04
- Decisions: Use a separate unattended Studio identity/configuration; verify server keys through existing trusted development-machine connections.
- Implementation: Created Studio Ed25519 key, appended restrict public-key entries to both home accounts, installed dedicated host-key/config files. Both BatchMode/strict SSH probes pass; rsync available on endpoints.
- Open: Final snapshot publication paths, read-only transfer restriction, real repository encryption/key recovery and full pull/restore acceptance.
- Risks/Assumptions: restrict disables forwarding/PTY, not arbitrary account commands. Existing account permissions still apply. No private key copied, production change, service restart or scheduled job.

### Update 2026-11-06 00:02
- Decisions: Use official Homebrew Borg 1.4.5; native macOS detection now works with installed Homebrew 7.0.12, without bypasses.
- Implementation: Installed Borg and required dependencies on Studio. Synthetic create/zstd, full data integrity check and extraction pass; exact bytes, Unicode, empty file, symlink and file mode verified. Evidence path recorded in production-backup-inventory.md.
- Open: Studio SSH trust/authentication; real repository encryption/key recovery; coordinated home snapshots, pull and full isolated restore rehearsal.
- Risks/Assumptions: Homebrew updated dependency links including default Python 3 to 3.15 and OpenSSL to 4. Unencrypted synthetic repository is test-only. No real backup data or service/schedule changes.

### Update 2026-11-06 00:00
- Decisions: Keep home DNS configuration; user changed Private Relay setting for Studio networking.
- Implementation: Verified correct system DNS resolution and SSH reachability for both home servers; recorded evidence in backup inventory.
- Open: Verified SSH host-key trust and receiver authentication; Borg installation remains blocked by Homebrew macOS detection.
- Risks/Assumptions: Connectivity is confirmed, not authenticated access. No remote files or services changed in this check.

### Update 2026-11-05 23:56
- Decisions: Keep the configured home DNS server; diagnose stale system resolution rather than replace DNS settings.
- Implementation: Direct DNS answers verified for API/media; attempted authorized Borg installation and Homebrew metadata update. Documented results in backup inventory.
- Open: Privileged macOS DNS cache reset; supported Borg installation on Studio macOS 27.
- Risks/Assumptions: Borg installation failed on unsupported macOS detection; brew update reports current. No backup or repository initialized, no server changes.

### Update 2026-11-05 23:48
- Decisions: Prepare Studio as a separate home rehearsal receiver using Homebrew and Borg 1.4 compatibility; leave production backups unchanged.
- Implementation: Verified SSH, ARM64 Homebrew, protected backup directories and power settings; documented receiver prerequisites in production-backup-inventory.md.
- Open: Owner acceptance of Xcode license; correct Studio DNS for API/media; Borg installation and receiver SSH setup, then matched snapshot/restore rehearsal.
- Risks/Assumptions: Homebrew inspection is blocked by the license; both home servers resolve to 240.254.254.254 on Studio and SSH times out. No package, schedule, repository or server changes made this turn.

### Update 2026-11-05 18:25
- Decisions: Preserve the existing office Mac rsync/Borg pull workflow when designing Jena backups; production inspection remains read-only.
- Implementation: Documented LaunchAgent schedule, exact source/destination paths, Borg retention, latest successful run and server-to-office RDF SHA-256 parity in docs/production-backup-inventory.md.
- Open: Coordinated database/media/operational-state snapshot publication; unattended LaunchAgent behavior; Borg key recovery and isolated restore acceptance.
- Risks/Assumptions: Existing media copy reads live Fasnacht data 45 minutes after RDF export, omits other projects/operational state and has unreliable failure-mail control flow. No backup, restore, prune, integrity job or remote configuration change was executed.

### Update 2026-11-05 18:15
- Decisions: Inspect production backups read-only; preserve the user's office-computer intranet pull model for the Jena design. Home is only a backup/restore rehearsal target.
- Implementation: Recorded installed 03:15 GraphDB/Fasnacht export job, effective harvest lock, retention and latest gzip integrity/hashes in docs/production-backup-inventory.md. Last production run succeeded in eight seconds. Inspected media-host schedules; office pull script remains unknown.
- Open: Identify/read office pull job and existing restore procedure before designing complete matched Jena/media snapshot publication and external restore acceptance.
- Risks/Assumptions: Current inspected script alone does not capture all operational/media state; external job may cover more. HTTP error handling, failure-mail control flow and separate latest pointers need attention in the successor. No production mutations, backup runs, exports copied locally or credentials read.

### Update 2026-11-05 17:49
- Decisions: Use graceful SIGTERM mobile draining for home maintenance; keep API ingress reachable until mobile completion. Do not forcibly terminate a converter/commit after an arbitrary 90-second wait.
- Implementation: Shared quiescence preflights drain support, uses Docker timeout -1, then closes API ingress. Console/memory/recovery workflows default to SIGTERM; legacy identity maintenance shares quiescence and reopens media ingress. Retained explicit empty-registry SIGINT compatibility. Real Ansible failure injection proves unsupported/failed drain never closes API ingress. 96 setup cases pass (92 passed, four skipped). Sibling media candidate a7b5d97ba17b is deployed; real SIGTERM exits zero in 0.159 seconds and 26 public API/media checks pass.
- Open: Off-host restore and wider write-heavy/long-running production acceptance; no production deployment or source push/merge.
- Risks/Assumptions: Maintenance may wait for a stuck worker until operator intervention. Ordinary Compose grace is 900 seconds; arbitrary host-stop policies differ. See sibling oldap-mediaserver/docs/mobile-worker-shutdown.md and results JSON for image provenance and test scope.

### Update 2026-11-05 17:22
- Decisions: Recover only stale persistent Jena namespace consumers via a host systemd timer; preserve API signatures, application writes, batch ownership and intentional stops. Serialize recovery with persistent planned-maintenance exclusion.
- Implementation: Added inode-based reconciler, ordered identity/API recreation, durable partial-repair ownership, three-attempt/30-second retry bounds, install and explicit home fault-test playbooks. Shared media quiescence and maintenance hooks cover coordinated home workflows and the legacy identity installer. Installed on home; final graceful restart/SIGKILL recover in 11.612/18.833 seconds, stable afterward. All 120 before/after reads pass with unchanged hashes; 95 setup cases (91 passed, four skipped), including 13 recovery tests, pass.
- Open: Mobile SIGTERM draining, off-host restore, longer/write-heavy capacity and production acceptance. Optional external alerting for exhausted recovery. No production deployment, image publication, push or merge.
- Risks/Assumptions: Fault checks quiesce writers; they do not prove in-flight write/lease recovery. Manual namespace work must pause automation. Interrupted maintenance remains paused across reboot. Batch work and uncertain writes are never replayed. See docs/jena-recovery.md and results JSON.

### Update 2026-11-05 14:03
- Decisions: Bound total Jena memory on the 16-GB home VM to 10 GiB, with 6 GiB heap, 512 MiB direct buffers and no container swap. Preserve images, service binary, data and public APIs.
- Implementation: Added Compose/candidate budgets, capacity preflight, guarded home rollout with configuration rollback, cgroup sampler and runbook/evidence. Deployed successfully on home with coordinated writer shutdown and namespace consumer recreation. 375 read requests pass, common responses match before/after, 90-second sample peaks at 2.52 GiB without OOM/swap/restarts. 82 setup cases: 78 passed, four skipped; syntax checks pass.
- Open: Automatic namespace recovery, mobile SIGTERM draining, longer/write-heavy capacity acceptance and off-host restore before production. No production deployment, image publication, push or merge.
- Risks/Assumptions: Cache residency/accounting changes across restart; do not claim measured resident-memory reduction as a lasting saving. The historical native OOM cause remains unidentified; the cgroup protects host capacity but can still terminate Jena under extreme demand. Rollback was not fault-injected on home. See docs/jena-memory.md and results JSON.

### Update 2026-11-05 12:09
- Decisions: Secure reviewed migration sources as local per-repository commits before further production readiness work; do not push, merge, publish or deploy in this step.
- Implementation: Added coordinated revision/verification inventory in docs/jena-git-checkpoint.md. Setup suite: 81 cases, four skipped; all executed tests pass. Reviewed deployment evidence and candidate changes; whitespace and Python syntax checks pass. Read-only home browser checks render archive records and stories.
- Open: Total Jena memory bounds, coordinated namespace recovery, mobile draining, authenticated acceptance and off-host restore before production; then coordinated release/merge.
- Risks/Assumptions: Existing skipped tests and earlier runtime checks retain their documented scope. No production or home configuration/data changed.

### Update 2026-11-05 00:52
- Decisions: Accept the official, unmodified Apache Fuseki UI on home with native administrative writes; keep dataset lifecycle in deployment and production unchanged.
- Implementation: Activated the single-JVM native listener (service SHA 42901bf6b98d8a92df2fce65b3799ee5dd45abb6e843ef7016a5a6d6da038694). Browser index matches the pinned Apache JAR; query editor, file upload, SPARQL updates and cleanup pass. 20 administration, 22 existing service, 13 setup and 26 public API/media checks pass. Updated configuration example, runbook and acceptance evidence.
- Open: Production-specific activation and existing production readiness gates. No public Python signatures or application images changed.
- Risks/Assumptions: Direct admin writes intentionally bypass OLDAP validation/permissions; protected receipts and managed text remain enforced. Initial Compose CLI failure was recovered, corrected and guarded by dry-run before successful activation. Offline snapshot: /srv/storage/oldap-fuseki-before-20261105T004721/api.tar. GraphDB credentials unchanged; test graph removed.

### Update 2026-11-05 00:45
- Decisions: Replace the custom query reader with official Fuseki, retaining independent console passwords and unchanged GraphDB credentials.
- Implementation: Added native administration overlay and coordinated home installer with preflight, offline API-host snapshot and rollback. Shared home stop/start tasks with the snapshot workflow. Removed custom reader source; official UI stays in the pinned Apache JAR. Home activation and browser verification in progress.
- Open: Finish home activation and live browser/API verification; production remains unchanged.
- Risks/Assumptions: Direct administrator writes bypass OLDAP validation/resource permissions by design. Native transactions share the single TDB owner and managed text index. No dataset creation/deletion/compaction through UI.

### Update 2026-11-05 00:28
- Decisions: Use independent home console credentials from the operator's private file; preserve GraphDB credentials exactly. Production remains undeployed.
- Implementation: Added independent Caddy/console credential variables and rollback of proxy environment; deployed fingerprinted console. Fixed RDF 1.2 nested term rendering and WSGI bytearray response; disabled unused Gunicorn control socket. Added live browser acceptance and raw WSGI regression assertion. Documented deployment, rollback and acceptance.
- Open: Existing production migration/recovery gates remain; console is read-only SELECT/ASK, not full Fuseki management.
- Risks/Assumptions: Administrator has dataset-wide read access. All 16 regressions and live browser checks pass, including 23 graphs and authentication/query barriers. Original GraphDB credential lines unchanged. Seven existing API/Jena/Redis/frontend containers retained IDs/start times; only Caddy recreated for credentials. Evidence: docs/jena-console-home-results.json.

### Update 2026-11-05 00:16
- Decisions: Add a Basic-authenticated administrative SELECT/ASK console to the existing Jena reader; do not open TDB in a second JVM or expose transaction routes. Reuse existing GraphDB administrator credentials; no normal OLDAP role semantics implied.
- Implementation: Added isolated console source/Compose overlay, fingerprinted deployment with rollback, optional home/production Caddy host, same-origin query gate, bounded results/time/concurrency and text-only rendering. Preserved SALSAH overlay compatibility and optional console namespace recovery during snapshots. Eight focused tests plus SALSAH/recovery regressions pass; deployment syntax checked.
- Open: Activate on home, verify real read queries and browser authentication using the operator's private credential file. Production hostname is prepared but not deployed.
- Risks/Assumptions: Admin reader can inspect application/admin graphs; receipt graph remains hidden by the existing protected dataset. Only SELECT/ASK with bounded SELECT limits; SERVICE/FROM and Unicode escapes disabled. Existing Jena 60-second query timeout remains authoritative. Original GraphDB and production images/configurations remain unchanged.

### Update 2026-11-04 23:56
- Decisions: Accept the four isolated app candidates on home after live verification; retain stable tags, production, data and existing roles.
- Implementation: Published/deployed digest-pinned oldap-app, SALSAH, Fasnacht and mediahelper/three workers. 28 live API/media checks pass; real browser views pass. Packaged HE-AAC ZIP/conversion succeeds on a two-second copy of the 1946 film, retaining original hash and audio profile. Six infrastructure container IDs/start times unchanged; seven protected registry tags unchanged. Exact references/backups: oldap-setup/docs/jena-apps-home-results.json and jena-apps-home.md.
- Open: Interactive authenticated writes/uploads and audible cross-browser HE-AAC acceptance; existing production migration/recovery/drain gates. No commits/merges made.
- Risks/Assumptions: SALSAH DNS now correct. API recreated only for registry/CORS. Media preflight profile omission was corrected before stopping services; successful run used guarded legacy mobile SIGINT with empty registry and no forced kill. SIPI-2 stays on 0.1.0.

### Update 2026-11-04 23:54
- Decisions: Include all Compose profiles in the staged media-image preflight.
- Implementation: Installed workers are profile-gated; default Compose config omits them. Added explicit --profile '*' to candidate validation and a real Compose regression resolving all four services. Four focused deployment tests pass.
- Open: Retry guarded media activation and complete live acceptance.
- Risks/Assumptions: Initial preflight stopped before any service shutdown or installed configuration change. The published runtime image is unchanged.

### Update 2026-11-04 23:39
- Decisions: Publish isolated, source-fingerprinted AMD64 candidates for home without moving stable or latest tags.
- Implementation: Added secret-free source snapshot preparation, digest-only frontend update/rollback and additive SALSAH candidate support with configuration backups. Sixteen deployment tests and playbook syntax checks pass.
- Open: Complete image/runtime verification, publication and home activation; SALSAH DNS requires correction.
- Risks/Assumptions: Working-tree fixes are included in the fingerprinted source bundle; no commit/merge or production deployment.

### Update 2026-11-04 23:02
- Decisions: Support SALSAH as an additive frontend on existing Jena installations without changing backend selection or exposing private identity callbacks.
- Implementation: Extended the known Compose topology guard for Jena/archive-policy overlays; added the internal-Jena path block to api.salsah.org. Regression coverage resolves the actual four-overlay stack and checks both public API domains. 13 SALSAH/Jena deployment tests and Ansible syntax validation pass.
- Open: SALSAH home hostname/DNS/TLS, API/media origin and trusted mail configuration, followed by explicit installation and browser acceptance.
- Risks/Assumptions: Existing GraphDB topology remains accepted. No playbook deployment, API restart, role or resource changes. Sibling SALSAH migration checkout records frontend/API compatibility results.

### Update 2026-11-04 22:53
- Decisions: Accept digest-pinned harvester RC2 on home after bounded real-source and native OCR checks; preserve normal GraphDB tags and production state.
- Implementation: Published/tested all three RC2 images (136 tests each), installed standard/OCR on home, completed one new Europeana publication and existing Swisscovery/PDF replay. Repeated CLI runs leave API snapshots identical; three public reads pass and preexisting resources are unchanged. Native OCR: 24.07 seconds, 34 lines, exact reference hash. Added reusable publication/home/OCR probes, first-install inputs and credential preflight. Evidence: harvester docs/jena-home-results.json and setup docs/jena-harvesters.md.
- Open: Production cutover, broader harvesting and optional scheduling remain separate. Source changes are not committed/pushed by this operation.
- Risks/Assumptions: RC1 was superseded after pre-write endpoint/configuration failures; published candidate tags were not overwritten. Existing PDF text was reused; fresh OCR was verified separately on a retained page. One new real Europeana record remains on home. No role changes or active API/backend restarts.

### Update 2026-11-04 22:43
- Decisions: Publish immutable Jena candidates and validate bounded real home harvesting; retain GraphDB tags and production state.
- Implementation: Extended home installer with optional retained first-install Swisscovery config/model, approved checksum validation and mounted config validation. Installed rc1 candidates and inputs on home; legacy endpoint rejection occurred before writes. Subsequent rc2 installation and bounded acceptance are in progress.
- Open: Complete native OCR, import/replay acceptance and record final published digests.
- Risks/Assumptions: Real home writes are authorized; no production imports or role changes. Source/model identities are retained from the synchronized production baseline.

### Update 2026-11-04 22:29
- Decisions: Keep harvester candidate tags separate and preserve installed Jena networking, policy and batch locks; retain independent harvester versioning.
- Implementation: Added standard/OCR batch image overlays, home-only digest installation playbook and backend-aware launchers. Candidate lock helper accepts the harvester version independently while enforcing coordinated core versions. 17 deployment/scheduling tests and three offline lock tests pass; playbook syntax passes.
- Open: Publish accepted images and execute home installation plus bounded real-source acceptance before production.
- Risks/Assumptions: Existing source configuration, Swisscovery mounts/model and publisher permissions are prerequisites. No batch, schedule or live service was started or changed. BMG-Archivist membership remains unchanged by user decision.

### Update 2026-11-04 22:05
- Decisions: Restore reviewed publication configuration on home; keep publisher role membership separate from private workspace roles and preserve resource-level authorization.
- Implementation: Added Fasnacht publication block from the established frontend policy example. Deployment now stages/validates references before replacing live policy, retains previous file and force-recreates only API for bind-mount refresh. Seven deployment tests and syntax validation pass; live publisher capability and two-resource DATA_RESTRICTED preview pass without apply. Account BMG-Archivist currently lacks ArchiveMediaEditor; assignment question remains pending.
- Open: User decision on that account's extra editorial role; then verify its capability. Actual publication remains user acceptance.
- Risks/Assumptions: No membership/resource changes, no public grants, no image rebuild, no production deployment. Configuring publication also enforces the existing publication-command safeguards and configured root creation grants. System/bootstrap admin status alone does not bypass publisher membership.

### Update 2026-11-04 12:22
- Decisions: Activate the exact published 1.0 RC API/Tools digests on home after a verified two-host offline snapshot; preserve test data and existing Java service bytes.
- Implementation: Snapshot 20261104-rc1-b completed: API 7,884,646,400 bytes, media 21,166,551,040 bytes; tar comparison with stopped sources and SHA-256 manifest pass. Recreated old namespace consumers during recovery, then updated API/identity and Tools selection through existing playbook. All 27 public checks pass, including exact equality of all 30 pre-update stories; 48 requests at concurrency 16 return 200 with complete response equality. Native Tools help and 21 setup tests pass. Recorded full sanitized evidence in docs/jena-1.0rc1-home-results.json.
- Open: Manual write/upload acceptance; total Java memory bounds, automatic namespace recovery, mobile SIGTERM draining, off-host restore and remaining production gates.
- Risks/Assumptions: Kernel journal proves global OOM killed Java at 08:32:27 CET with 14,790,676 kB anonymous RSS, despite post-restart Docker OOMKilled=false. Post-acceptance Jena memory about 2.2 GiB is not a long-run memory guarantee. First failed snapshot has no completion manifest; second legacy SIGINT stop required all eight mobile tables empty. Production and media image versions unchanged; no data migration. Credentials stayed in private local storage.

### Update 2026-11-04 12:02
- Decisions: Use supplied private Ansible credentials without displaying contents; retain current home test data and take an offline two-host snapshot before updating clients.
- Implementation: Added home-only snapshot playbook with fresh-path/container admission, writer shutdown, stopped-state checks, tar comparison/SHA manifest and ordered recovery. Recovery recreates namespace consumers after owner restart and refuses ingress after failures. Added fake-Docker success/failure tests and Make integration. First run rejected legacy mobile SIGTERM timeout/exit 137 and restored old services; second run uses explicitly guarded SIGINT only after verifying all mobile registry tables empty.
- Open: Snapshot verification, candidate client activation and public/concurrent acceptance are in progress. Proper mobile worker draining and automatic namespace-consumer recovery remain production gates.
- Risks/Assumptions: Single operator/no external writers; snapshots remain on their source hosts. Two recovery tests (including four injected failure subcases) and Ansible syntax/readiness checks pass. No mobile work was registered. Never accept the first incomplete snapshot as a backup; no source data or media image changes.

### Update 2026-11-04 11:46
- Decisions: Publish accepted 1.0 RC image IDs and prepare home update without resynchronizing production/test data.
- Implementation: Published API/Tools AMD64/ARM64 and multiarch indexes; verified protected tags unchanged. Pulled exact digests on home; native isolated transport passes nine checks. Recovered preexisting HTTP 502: Jena had restarted but API/identity retained a stale network namespace. Stopped/restarted existing clients in order; 26 public checks pass, 30 stories. Recorded publication/digests/current baseline; prepared deployment vars and checked playbook syntax.
- Open: Administrator access requested for coordinated backup on both hosts and client image update; no backup/image replacement yet. Investigate backend restart trigger and implement durable coordinated recovery before production.
- Risks/Assumptions: Current service source and jar hashes equal locally accepted wrapper despite older version label. API/identity use old images until explicit pending update. Docker reported OOMKilled=false; that does not establish restart cause. Current recovery changed only old client process state; data preserved. No production changes.

### Update 2026-11-04 00:20
- Decisions: Build isolated 1.0.0rc1 Jena API/Tools candidates locally from clean committed sources; preserve exact accepted IDs for later explicit publication.
- Implementation: Prepared durable release bundle, rebuilt matching Java service, built AMD64/ARM64 images with fingerprint 4d3c5ef8e1e1. All package/pip/UID checks and Tools CLI checks pass; both API architectures pass real packaged transport, authentication, contention, isolation and namespace replacement (18 PASS records). Recorded source commits, image IDs and dependency inventories in docs/jena-1.0rc1-images-results.json. Owned containers cleaned up.
- Open: Explicit publication and native home full-workflow/concurrency/recovery acceptance; media/harvester compatibility and production gates remain.
- Risks/Assumptions: AMD64 runs under Docker Desktop emulation; dependency resolution follows constraints rather than exact Poetry locks. Images reside in local Docker; bundle retains wheels/service/logs but no image archive. No push, registry manifest, deployment or stable/latest tag change. Docker emits a harmless missing-default build-argument lint warning; pinned base digest is explicitly supplied.

### Update 2026-11-03 23:54
- Decisions: Prepare 1.0.0rc1 for library/API/tools and the OLDAP Jena wrapper; final 1.0.0 waits for acceptance. Keep independent media/harvester versions and running environments unchanged.
- Implementation: Checkpointed HTTP pooling (e62651a) and API evidence (44cecf7). Aligned runtime/package/bump/OpenAPI/wrapper metadata; API/tools use portable 1.x requirements. Poetry solver regenerated locks offline from existing packages plus the exact new library wheel, with no path/source entry; library lock now tracked. Setup pins candidate wrapper and supports existing isolated image tags with prerelease metadata. Fixed tools bump command typo; documented local wheel/editable workflows and artifact hashes.
- Open: Final clean candidate images/home acceptance, media/harvester 1.x compatibility, production recovery/update gates and explicit package/image publication. Index installation cannot fetch the unpublished library RC; use local wheels/editables as documented.
- Risks/Assumptions: 297 installed offline tests + 26 subtests, 3 installed HTTP tests, 22 rebuilt-service checks including 300 commits, pip check, OpenAPI and three rc-to-final dry runs pass. Offline lock tests: 2 + 2 subtests; image candidate tests: 7. API/tools locks retain third-party versions; fresh pip wheel test uses declared constraints, not exact lock versions. No push, tag, merge, published image or deployment. Existing Poetry/Typer/RDFLib deprecations remain.

### Update 2026-11-03 23:41
- Decisions: Checkpoint setup migration and inherited harvesting work locally; distinguish accepted home rehearsal from unfinished production release/restore workflows. No remote execution, merge, push or publication.
- Implementation: Reviewed candidate preparation, frozen source/activation, callback namespace lifecycle, bounded updates, media-key alignment and isolated image publisher. Activation refuses prior target-opening markers; freeze requires GraphDB. Rollback enumerates existing containers, stops/removes clients before backend and aborts on errors instead of ignoring them. Extended test target and release/readiness documentation.
- Open: Commit library HTTP pooling/API evidence, coordinate 1.0 wrapper/package versions and consumer constraints, exact final artifact/home acceptance, production writer inventory/update lifecycle and off-host restore. Home-only playbooks must not be relabelled as production automation.
- Risks/Assumptions: 60 tests + 34 subtests pass; one optional Linux/container harvesting lock test skipped. Nine Jena playbook syntax checks pass. Actual rollback commands tested under fake Docker failures (inventory/stop/remove), partial and empty container sets; no real backend started. Existing same-host backup and earlier library restore evidence do not establish off-host production recovery. Concurrent operators during cutover remain unsupported.

### Update 2026-11-03 22:10
- Decisions: Prepare coordinated core OLDAP 1.0 release before merge; keep independent media/frontend versions and current working trees intact.
- Implementation: Fetched four origins, checked ancestry and committed merge trees, inventoried working-file hashes, compared setup harvesting changes with the original checkout, reviewed local workflows/version/publishing recipes. Added concrete merge plan and four PR drafts; documented dependency and final artifact gates.
- Open: Review/commit outstanding migration files, verify hosted automation, update/test 1.x dependency ranges and final release tooling, record deployed GraphDB baselines, then merge and perform final home acceptance. No version files, branches, indexes, tags, remotes or services changed apart from fetch-updated remote refs; no merge/push/publication.
- Risks/Assumptions: Clean committed merges do not cover uncommitted behavior. Library main predates the 134-commit ontology refactor. API has an editable dependency; tools/media/harvesters exclude 1.x. Existing home images were built from dirty snapshots. GitHub/Docker Hub external triggers not verified. Preparation is documentation-only; inventory references pre-documentation hashes.

### Update 2026-11-03 19:33
- Decisions: Accept and deploy RC4 bounded BEGIN-only retry on home. No public signature, GraphDB, worker event, lease or uncertain-write semantics change.
- Implementation: Library retries explicit BEGIN 409 with fresh journaled IDs, at most five attempts and 50/100/200/400 ms backoff. Published isolated API/tools RC4 fingerprint e3903e70a220, stable/latest unchanged; bounded client playbook updated API/identity, retained Jena/Redis/data/policy and timestamped environment backup. Real contender test passes on both local architectures and isolated native home before/after replacement, with exactly one UPDATE and COMMIT. Public home checks pass; 30-story response equals RC3, fulltext/media unchanged, 3 IMPORTED/1 INVALID and no active claims, normal worker polling.
- Open: User may run a ZIP practice test. Persistent contention and other failures still surface normally; worker lease recovery remains a separate policy. The original unlogged validation callback cause cannot be proven retroactively.
- Risks/Assumptions: Explicit BEGIN 409 proves no admission; every other admission failure retains uncertain ownership and is not retried. No UPDATE/COMMIT replay. Tests: 61 library + 3 subtests, 54 API, 29 packaged transport; native acceptance used temporary separate data and cleaned its containers/storage. Two stale resource test doubles gained the existing resolved_properties method; no resource runtime change. Evidence: sibling setup docs/jena-begin-retry-rc4-home-results.json. Production and media image unchanged.

### Update 2026-11-03 19:01
- Decisions: Package bounded Jena BEGIN-only retries in RC4; preserve public APIs, worker leases and uncertain-write recovery.
- Implementation: Sibling library uses at most five fresh-ID admissions after explicit 409 only (750 ms total backoff). Added synchronized real-service contender acceptance to setup peer; no test data on home. Sixty-one library tests plus three subtests and 54 API import tests pass. Two stale SimpleNamespace resource test doubles now provide the existing resolved_properties method; runtime resource code unchanged.
- Open: Build/accept/publish RC4 fingerprint e3903e70a220, then bounded home update and native acceptance.
- Risks/Assumptions: Persistent writer contention can still surface normally; no retry of UPDATE/COMMIT, lost replies or HTTP errors other than BEGIN 409. No production or media image update.

### Update 2026-11-03 18:35
- Decisions: Deploy private-safe import 503 diagnostics; retain public contracts, validation rules and transaction/lease behavior. Distinguish proven current BEGIN contention from the unlogged historical validation callback failure.
- Implementation: Released/deployed RC3 fingerprint 55372bad3896 on home. Native diagnostic self-test and public auth/search/media checks pass; import states remain 3 IMPORTED / 1 INVALID. Actual post-update import claims logged OldapErrorAlreadyExists in transaction_start/_send (HTTP 409), later normal 204; export polling recovered to 200. Nine setup tests, 54 local import tests, 10 packaged audit/view tests and both-architecture transport/replacement/BEGIN-contention checks pass. Client update now retains a timestamped environment backup per run. Evidence: setup docs/jena-diagnostics-rc3-home-results.json.
- Open: Original 16:39 validation callback exception cannot be reconstructed from old logs. Next improvement should address explicitly refused BEGIN admission and/or exact-event result-publication retry while retaining heartbeat; uncertain UPDATE/COMMIT must never be blindly replayed. No retry behavior was changed in this diagnostic task.
- Risks/Assumptions: Five-minute stall is the persisted worker lease after failed publication. Current contention was observed immediately after client replacement and recovered without intervention. Publishing resumed after network interruption only after exact accepted OCI digest checks; existing tags were not overwritten, stable/latest before/after unchanged. A broader network-disabled packaged test needed Redis and failed only at its staging lock; its local Redis-backed test passed, and packaged diagnostics-only tests passed. No production or media image change.

### Update 2026-11-03 17:59
- Decisions: Release bounded import failure diagnostics without changing public errors or retry semantics. Historical callback exception remains unknown.
- Implementation: Added a real concurrent-BEGIN refusal assertion to disposable network acceptance; API logging regression suite has 21 passing tests. Preparing separate Jena RC3 for home only.
- Open: Complete release acceptance/publication/deployment and observe private-safe import errors; document whether admission contention occurs in practice. Keep existing user import records untouched.
- Risks/Assumptions: Five-minute delay follows worker claim expiry after failed result publication; simultaneous export/import transactions are a plausible trigger. No automatic replay of writes, shortening of leases or production change.

### Update 2026-11-03 17:44
- Decisions: Diagnose the stalled 18.6 MB home ZIP import without resubmitting, cancelling, changing validation policy or altering job state.
- Implementation: Read-only investigation confirmed upload HTTP 201 at 16:38:51 UTC; validation report completed at 16:39:02; first validation-result callback returned 503 at 16:39:04. Worker automatically reclaimed after its five-minute lease and published INVALID at 16:44:04. Verified retained report through the API record client including checksum: three PDF_NOT_PDFA_1_OR_2 and one TEXT_INVALID_UTF8; 15 packaging artifacts ignored. No application code or deployment changed. User confirmed earlier ZIP export browser download works.
- Open: First callback's transient 503 cause is unknown: the existing handler suppresses OldapError/RuntimeError detail. Investigate diagnostic logging and retry behavior before claiming this delay is fixed. The user can inspect the now-available report and correct files. Separate observed mobile lifecycle 503 reports missing/short service JWT configuration; not changed in this investigation.
- Risks/Assumptions: The long wait was not transfer or validation throughput. Automatic recovery completed during diagnosis. No records were imported; INVALID policy already removed temporary ZIP/extraction, retaining the report. No diagnostic write/transaction was executed; a proposed abort-only probe stopped before transaction start because recovery had already cleared the claim.

### Update 2026-11-03 14:54
- Decisions: Complete the existing stalled home export, without cancellation/recreation; keep worker JWTs and public/library signatures unchanged. Production and stable/latest image tags untouched.
- Implementation: Deployed narrow Caddy Jena-only matcher and API RC2 service-account access tokens. Separate API/tools AMD64/ARM64 images use fingerprint 95c8b339149f; bounded playbook updated identity/API only, preserving Jena storage/Redis/policy. Fixed network acceptance to use the independent identity sidecar and remove both consumers before namespace replacement. Existing worker claimed the original job and reached READY: 13 files, 12,724,905 ZIP bytes, CRC/integrity and SHA256 match; build ~0.37 s, claim-to-worker completion ~1.84 s. Evidence: sibling setup docs/jena-service-rc2-home-results.json.
- Open: User downloads the ready artifact in the browser; delivery itself has not been exercised as the owner. Full import/mobile workflows remain separate acceptance work. Frozen story hash differs; RC1 and RC2 read-only requests against current data return identical 30-story responses, so no exact frozen-source parity is claimed.
- Risks/Assumptions: Original delay was queue blockage, not ZIP compression throughput. Public login/upload-auth/fulltext/media/frontend checks pass; 43 focused API tests and both-architecture packaged transport acceptance pass. New access tokens stay inside API. Caddy recreation is required after atomic bind-file replacement; reload alone sees the old inode.

### Update 2026-11-03 14:42
- Decisions: Repair stalled home ZIP export without replacing/cancelling the user's queued job. Narrow proxy isolation to the Jena namespace; service-authenticated import/export/mobile routes must remain reachable. Keep GraphDB non-token service behavior; API-owned Jena service connections issue an internal transport token using existing API signing access.
- Implementation: Corrected Caddy matcher/template and added home proxy repair playbook; atomically replaced bind-mounted configuration requires Caddy recreation, not in-container reload of its old inode. Live unauthenticated export claims now return 401 instead of proxy 404; Jena callback remains blocked. Corrected four API service-connection constructors and added both-backend regression coverage (43 focused tests pass). Preparing new isolated RC2 API/tools images and a bounded home client-update playbook; no library API/signature or worker credentials changed.
- Open: RC2 build/accept/publication/deployment running; verify existing job reaches READY and ZIP integrity/download afterwards. Extend acceptance to worker-authenticated paths, not only public read/upload probes.
- Risks/Assumptions: Original job remained QUEUED, 13 files / 12,721,419 bytes, no attempt progress. Two independent blockers: broad /internal/* proxy rule and explicit issue_access_token=False incompatible with Jena. Production and normal image tags remain untouched; internal API tokens are never returned to media workers.

### Update 2026-11-03 14:18
- Decisions: User requested enabling archive structure management on home. Activate only Fasnacht structure policy using established ArchiveStructureEditor/ArchiveMediaEditor roles; do not enable the separate publication policy or assign users new roles.
- Implementation: Added reviewed structure-only policy, optional read-only Compose policy mount for API and future direct clients, and home-scoped enable playbook. Validated every referenced role/class/property against the live Jena model before activation, retained original environment, then recreated only API. Runtime capabilities report enabled/manage/create for admin, enabled but no manage/create for anonymous; user's existing structure role confirmed. Evidence: setup docs/jena-archive-policy-results.json.
- Open: User reloads archive management and exercises actual edits/creation in home testing. No test archive records were created and no end-to-end structure mutation is claimed. Production unchanged; direct writer release gates remain.
- Risks/Assumptions: Home had no OLDAP_ARCHIVE_POLICY_FILE, so the disabled message was accurate. Policy preserves existing data-level permission checks; role membership alone does not replace them. API, tools and harvester configuration share the read-only policy; only API runs/recreated. Fifteen focused setup tests and playbook syntax pass. Policy deployment and Jena overlay selection must be preserved on future updates.

### Update 2026-11-03 14:00
- Decisions: Synchronize the active API access-token verification key/issuer/audience to existing home media consumers after cutover rotation; never distribute refresh/admin secrets or introduce new access-token consumers.
- Implementation: Added shared home media-access tasks and a bounded repair playbook. Inventoried five environment files; only mediahelper-access.env contains the access key. Privately backed up and updated its three settings; Compose recreated the helper to load the new environment, other workers remained unchanged. First activation now synchronizes media before reopening and uses Compose recreation instead of docker start. Added valid/missing/invalid-token upload checks to the public acceptance runner.
- Open: User retries the real image upload. Acceptance intentionally omits project/file fields and verifies the exact form-validation response, proving authentication without creating data; it is not an end-to-end conversion/storage test. Production release/recovery gates remain. Any future full provisioning must use coherent signing keys for API, identity verifier and mediahelper.
- Risks/Assumptions: The initial activation rotated API access/refresh keys but omitted the media access verifier, causing HTTP 401 for newly issued valid tokens. Runtime verification settings now match exactly; media-token key and all images/data remain unchanged. Fresh admin-token upload reaches HTTP 400 Missing projectId field, missing/invalid tokens return 401. Full public smoke passes: 30-story digest unchanged, fulltext AND search, signed IIIF/JPEG and frontend availability. Evidence: setup docs/jena-media-access-results.json. No credentials/token bodies are retained in repository evidence.

### Update 2026-11-03 00:41
- Decisions: Accept the separate private identity pool after native home parallel/browser tests; retain access verification semantics and public API signatures. No data import, cache clearing, credential rotation or registry publication.
- Implementation: Home repair completed with oldap-jena-identity healthy on loopback 8001; API/backend/identity namespace recreated together and media resumed. Public smoke rerun passes including exact 30-story baseline, fulltext and signed image. Browser shows archive 665 media/422 objects/15 events and populated stories. Final parallel test: all 48 responses HTTP 200 at concurrency 16 and equivalent complete content. Updated lifecycle, templates, README, master context and evidence. Fourteen focused tests, four playbook syntax checks and both diff checks pass.
- Open: Production gates from the preceding activation remain. API workers can emit full list IRIs or equivalent QNames depending on loaded prefixes; deterministic serialization can be addressed separately. Native/non-container deployments must also avoid sharing a bounded public worker pool with callbacks.
- Risks/Assumptions: Initial strict parallel hashes differed solely for known list IRI/QName spellings; retained those reports and added property-scoped normalization using the frozen export's namespaces, with a regression ensuring changed resources/literal text are still detected. Successful evidence: setup docs/jena-concurrency-semantic-results.json and docs/jena-home-after-identity-results.json. Private callback startup works with network disabled; no admin/database secrets are distributed to it. Existing mobile shutdown delay remains unchanged.

### Update 2026-11-03 00:36
- Decisions: Isolate private identity callbacks from the public API worker pool; increasing public worker counts cannot remove the cyclic capacity dependency. Public API signatures, data and published images remain unchanged.
- Implementation: Added a minimal deployment WSGI entry point reusing the installed identity blueprint and TokenCodec, in a separate loopback-only container on port 8001 with only access-token/callback credentials. Updated Compose, preparation and activation lifecycle; added a coordinated home repair playbook and representative sequential/parallel archive acceptance runner. Added topology assertions; installed-image verifier passes with networking disabled.
- Open: Home repair is running; complete 16-way archive/story/taxonomy acceptance and browser verification, then record final evidence.
- Risks/Assumptions: Original 16-way Agent burst reproduced nine HTTP 503 responses at roughly 2/4 seconds while Jena remained running. Sequential initial cutover checks missed this capacity cycle. Namespace owner and all persistent consumers must be recreated together; no GraphDB rollback or data import is involved.

### Update 2026-11-03 00:30
- Decisions: Activate only home.org; retain GraphDB data/backups and preserve normal DockerHub tags. User-approved DATA_PERMISSIONS correction and inactive orphan memberships are applied. Rotate access/refresh keys; passwords are unchanged.
- Implementation: Completed two-host frozen backup and public Jena activation with pinned images. First private activation rolled back successfully after detecting missing explicit staging Redis configuration in the legacy Compose base; fixed API/tools/harvester settings, retested the exact base privately, then repeated freeze/backup and activated successfully. Removed stopped rehearsal containers/network, retaining all bind data. Added public acceptance runner and scalar-preservation regression; recorded sanitized evidence in setup docs/jena-home-results.json. Final 12 deployment/image/content-verifier tests and both repository diff checks pass.
- Open: Production-specific writer/harvester releases, reviewed mediahelper authorization fix, graceful mobile-worker shutdown, independent off-host backup/restore and coordinated Jena routine updates. Canonical ontology cleanup and other projects' fulltext field inventory remain separate. No production deployment or Git commit/push.
- Risks/Assumptions: Final source SHA matches rehearsal; 65,376 target application quads, 16 users; synthetic write-test user removed. All 30 story responses match GraphDB; fulltext AND search yields 10 equal hits in either word order; real login, signed IIIF/JPEG and frontends pass, local HTTPS status passes. New verifier initially dropped scalar values; corrected and exact baseline hash now matches. Source GraphDB had no fulltext connectors, so no fulltext parity claim. Backup directories dated 20261103 on API/media; earlier 20261102 copies retained. Mobile worker required forced stop after 90s with no queued operation files; all media workers now run. Reopened target writes prevent blind GraphDB rollback.

### Update 2026-11-03 00:01
- Decisions: User selected DATA_PERMISSIONS for the duplicate WriterRecoveryOperator default; four orphan annotations remain inactive. Preserve the original source export. Target API rotates access/refresh keys at cutover so stale claims cannot survive.
- Implementation: Added target-only guarded SPARQL correction and applied it to the candidate. Corrected Redis durability to appendfsync=always/noeviction after the library rejected default configuration. Candidate API create/login/update/delete acceptance passes; synthetic user removed. Added home-only freeze/backup and rollback-protected activation playbooks; documented operator sequence.
- Open: Media backup is running with source API/GraphDB/Redis and media writers stopped; activate only after successful two-host manifest. Final public endpoint/media verification and production-specific release/update gates remain.
- Risks/Assumptions: Final frozen RDF hash equals the initial source export exactly. Source coordination DB 1 empty; two imports IMPORTED, one export DELETED; no application timers found. Jena and GraphDB story responses match (30). Source GraphDB has zero Lucene connectors; Jena has nine configured fields and positive search results, so no fulltext parity claim. Installed mediahelper auth functions differ from reviewed local fixes; media release acceptance remains a production gate.

### Update 2026-11-02 23:45
- Decisions: Prepare and rehearse full source data on home.org before replacing its public GraphDB API; user authorizes stopping GraphDB there after readiness.
- Implementation: Prepared /srv/storage/oldap-jena-home-20261102 with verified release/service keys and digest-pinned images. Added isolated rehearsal overlay/playbook: own Redis/data/API, localhost:18000 only, no public route changes. Fixed copied launcher permissions explicitly to 0755. Added read-only account/project/model parity command; five Compose/deployment tests pass.
- Open: Resolve one account role-map discrepancy and four orphan membership annotations with user. Complete canonical model/data migration, source freeze/backup, writer/media recovery and coordinated public activation.
- Risks/Assumptions: Source stack unchanged. Candidate full API/Jena/Redis running; initial import is a live-read rehearsal. Failed initial startup was launcher mode, corrected; partial Ansible resume then stopped at undefined build fact after applying chmod, original copied artifact hashes were already verified. Resume of rehearsal startup succeeded. Credentials not written to repository or command arguments.

### Update 2026-11-02 23:25
- Decisions: Separate Jena RC image workflow is the only publication path in migration checkouts; normal registry tags and latest remain untouched.
- Implementation: Added allowlisted source snapshots, source-matched local wheels, staged local package versions, digest-pinned runtime, per-architecture builds, installed-image acceptance and guarded no-rebuild publication. Candidate Compose/Ansible require explicit API/tools digests. Recorded workflow and published references in README.md and docs/jena-images-results.json.
- Open: Full API startup with real accounts/data, migration and coordinated activation/update; harvester release remains separate. Preserve source snapshots because these checkouts contain uncommitted work.
- Risks/Assumptions: Ten publication/deployment tests, wheel inspection, both-architecture imports/dependency/CLI/UID checks and packaged real-Jena transport acceptance pass. Published API digest also passes on native x86_64 api.home.org. Registry multiarch indexes verified; current normal version/latest digests unchanged. Initial candidates superseded to preserve runtime UID contracts; only final c1cb0919375a candidates published. Existing GraphDB/API unchanged; owned test resources removed. No Git/PyPI publication. Evidence: oldap-setup/docs/jena-images-results.json.

### Update 2026-11-02 22:58
- Decisions: Dedicated migration/jena checkout under OLDAP-Jena, based on local main 938f7ed plus inherited uncommitted working-tree changes; original checkout untouched. Jena owns a private shared network namespace; API/tools/harvesters join it, preserving the API bridge alias.
- Implementation: Added opt-in Compose overlay, private config templates, new-candidate-only Ansible preparation and Make targets. Removed only GraphDB dependencies, preserving writer health/policy. Proxy rejects /internal/*; legacy provision/reset refuse selected Jena. Added network acceptance runner, real identity-route fixture, merge/template/proxy checks and production migration/lifecycle instructions in README.md.
- Open: Matched immutable application/direct-writer releases, full API startup and source/account/media migration, writer fencing/reconciliation, coordinated activation/update automation and production acceptance. Preparation playbook not executed remotely; candidate env must not replace installed .env.
- Risks/Assumptions: Both local ARM Docker and x86_64 api.home.org pass real callback/transaction/isolation and namespace-replacement checks, including persisted data before the next write. Nine configuration/writer tests and three Ansible syntax checks pass. Fixture PID 1 now handles SIGTERM; inherited API expose metadata is reset. Final local/remote runs repeated with this merge correction. Owned test resources/uploads removed, existing GraphDB/API continue running; Java runtime image cached. No source/production data, installed configuration or endpoint changes. Evidence: docs/jena-network-results.json.

### Update 2026-10-26 23:09
- Decisions: Make harvesting launchers independent of the caller working directory.
- Implementation: Use absolute COMPOSE_FILE paths; --project-directory alone does not anchor relative environment-provided paths. Added a regression invoking real Compose configuration from another directory for both sources, including an overridden .env selector. Ten focused scheduling/Compose/update tests, shell syntax and diff checks pass; no import or mail sent during tests.
- Open: Rerun make install-harvest-schedule-vm to replace the deployed launcher and finish activation.
- Risks/Assumptions: First installation stopped at CLI preflight, before service/drop-in/timer installation and enablement. Existing configuration and data are preserved on retry.

### Update 2026-10-26 23:06
- Decisions: Add opt-in VM-only Sunday 05:00 Europe/Zurich harvesting; serialize backup and per-source jobs on one local-filesystem lock, and email separate concise source summaries using the backup's existing mail transport/addresses.
- Implementation: Added first-install playbook/Make target, shared installation/update tasks, systemd service/timer, source launcher and lock overlay, inherited-fd lock wrapper and sequential reporting script. Backup script/env/timer remain unchanged; a service drop-in wraps ExecStart. Manual Swisscovery delegates to shared locking after installation. Existing deployed image/config versions are reused; routine deploy maintains installed scheduling without enabling paused timers. Versioned private per-source logs remain on VM; missing summaries/nonzero exits/mail failures fail the cycle without suppressing the second source.
- Open: Operator must run make install-harvest-schedule-vm with sudo password; no timer or backup service configuration was activated. No real report email sent yet. Future manual backup runs must use systemctl rather than executing the script directly.
- Risks/Assumptions: Direct Compose/ad hoc launches bypass coordination. Lock is shared only between cooperating backup/harvesting jobs, not ordinary interactive writers. Local Linux filesystem and existing root containers required; installer checks idle jobs and current backup command. Persistent timers can catch up missed runs. Nine focused tests plus both Ansible syntax checks and shell syntax pass. Real VM test with deployed 0.1.13 image confirmed container-to-host lock exclusion across exec and release after container stop; isolated test container/temp files cleaned. VM calendar confirms next regular run 2026-11-01 05:00 CET. Mail success means local transport acceptance, not confirmed inbox delivery.

### Update 2026-10-26 21:17
- Decisions: Report missing first-install input files explicitly rather than failing silently.
- Implementation: Added actionable Make preflight diagnostics; created the user's private installation input file from the documented approved VM paths/model checksum without credentials.
- Open: User reruns installation; no VM changes performed.
- Risks/Assumptions: Remote input paths and published OCR tag remain subject to installer validation.

### Update 2026-10-26 00:20
- Decisions: Integrate the OCR image into normal releases and serialize Swisscovery batches on the production VM without adding a scheduler.
- Implementation: Added explicit Swisscovery Compose override/launcher, approved-input installer and routine release preflight. Inherits installed writer configuration, keeps Europeana defaults, stores config/model/reports/lock persistently and limits CPU/RAM. Shared flock covers complete run; exit 75 on overlap. Added Compose merge and Docker overlap/crash-release tests. Validation: 36 setup tests pass plus the separately enabled Docker overlap/TERM/KILL test; both Ansible syntax checks and package-version check pass. Complete amd64 image builds on Mac and natively on the VM; CLI and actual production Kraken model load pass natively. OCR dependency inventory exactly matches the successful production image. Local model execution encountered a QEMU segmentation fault; native checks pass. VM lock filesystem confirmed ext4. Removed only this verification image and its 14 newly created cache records from the VM after testing.
- Open: Publish a new immutable release pair and run the first-install playbook on the VM. No registry publication, production activation, import or scheduler changes performed.
- Risks/Assumptions: Batch lock requires a shared local Linux filesystem on one host; macOS file sharing does not provide equivalent flock behavior. Ad hoc launchers/entrypoint overrides bypass it. Existing imported data, ontology and selection rules are unchanged.

### Update 2026-10-01 11:50
- Decisions: Accept user-deployed project-identity optimization on the VM; retain four workers/two threads.
- Implementation: Recorded deployed API 0.2.31 / oldaplib 0.7.25 source verification and read-only before/after evidence; updated context and relevant performance/worker documentation. No application code or deployment configuration changed.
- Validation: 1,152 timed reads pass; all 17 baseline contents and public HTTPS checks match. Resource medians improve 10–13%, summaries 4–10%. At 16 readers: median/p95 167/591→143/559 ms, API CPU 1.78→1.57 cores. Existing 50,396-binding RDF fingerprint, containers and service PIDs unchanged; temporary VM files removed.
- Open: Larger representative data and sustained mixed-user sizing remain separate; no worker maintenance indicated by this workload.
- Risks/Assumptions: One sequential short warm anonymous comparison, not maximum capacity. Search/fresh-model gains not demonstrated; recovery p95 varies upward. Separate final verifier excludes the completed load-client process; within-run service-process guard passed. Existing local changes preserved.

### Update 2026-10-01 00:27
- Decisions: Retain four workers/two threads after successful measurement of the user-deployed serializer optimization.
- Implementation: Documented API 0.2.30 / oldaplib 0.7.24 runtime/source verification and linked accepted VM before/after evidence; preserved existing local documentation edits.
- Validation: Complete rerun passes 1,132 timed reads and public HTTPS checks; all 17 references and the 50,396-binding RDF fingerprint match. Median/p95 at 16 readers: 232/649→167/591 ms, API CPU 2.13→1.78 cores. Containers/PIDs unchanged; temporary VM files removed.
- Open: Local Project/model-copy profiling; no worker maintenance needed for current findings.
- Risks/Assumptions: First attempt excluded after transient helper processes triggered the old sampler guard; corrected sampler has 19 passing offline checks and a successful complete rerun. Short warm anonymous workload, not capacity/HMB sizing. No infrastructure/configuration change or data write during measurement.

### Update 2026-09-30 23:30
- Decisions: Record read acceptance of the user-deployed API without changing workers, configuration or existing data.
- Implementation: Updated Docker worker documentation/context with VM baseline and linked the API repository's reproducible Linux/Docker read tooling and reports.
- Validation: 2,409 successful timed reads across exact-reference/full-batch runs; full batches at 16 readers reach 16.13 requests/s and 649 ms p95. Unchanged 50,396-binding RDF fingerprint, container identities and service PIDs; public HTTPS read checks pass; temporary VM directory removed.
- Open: API/library per-request CPU profiling; controlled worker-count comparison and isolated release-image write/recovery rehearsal remain separate.
- Risks/Assumptions: Short closed-loop warm anonymous reads on current data; no pre-deployment VM baseline, HMB sizing or Enterprise/async conclusion. No deployment, restart, cache flush or RDF update performed during these measurements.

### Update 2026-09-30 01:15
- Decisions: Keep native laptop single-process; expose Docker worker tuning without silently changing existing 4-worker/2-thread defaults. Reuse and validate existing container-level recovery rather than redesigning it.
- Implementation: Added bounded Ansible worker/thread variables, rendered Compose settings, shared preflight and explicit installed-config maintenance playbook. Extended isolated Docker probe with current real API/library sources, worker SIGKILL/replacement, all-worker gate checks, fresh-container recovery and post-finish commit. Documented maintenance, cache lifecycle, limits and acceptance evidence.
- Validation: 34 setup tests and both playbook syntax checks pass. Final source-verified 2/4-worker Docker probes pass all recovery/rollback/preservation/commit checks; no core recovery library changes. Preliminary fixture issues (legitimate contention and bundled-source precedence) corrected before acceptance.
- Open: Build and rehearse the actual release image; perform controlled 2/4-worker measurements on the eight-vCPU VM. Configuration changes require the existing stopped-writer maintenance boundary.
- Risks/Assumptions: No deployment or production credentials used. Tests own isolated GraphDB 11.3.0/TLS Redis/cache and synthetic marker transactions; not full business-operation or distributed-failure coverage. Existing unrelated SALSAH changes remain intact. Runtime source assertions prevent accidentally testing the dependency image's older API.

### Update 2026-09-27 23:43
- Decisions: Preserve the deployed mobile-media feature selection during the SALSAH CORS rollout; do not infer activation from the host default.
- Implementation: Corrected the guide to explain the production mobile=true inventory override, the previously documented false rollout override, safe JWT-preflight troubleshooting and the conditional deployment command.
- Open: Confirm current production mobile-worker state and which Vault validation fails; read-only SSH Docker inspection required interactive sudo and could not complete.
- Risks/Assumptions: No secrets read or changed; no deployment performed. The 2026-09-11 rollout log is historical evidence, not confirmation of current runtime state.

### Update 2026-09-27 23:21
- Decisions: Make SALSAH deployment instructions explicit about repository, machine and workflow scope.
- Implementation: Expanded the guide with repository/path and environment tables, ordered release/install commands, registry examples, update boundaries, acceptance checks and rollback limitations; checked targets against current Makefiles/playbooks.
- Open: Release publication and production acceptance remain separate operational steps.
- Risks/Assumptions: Documentation only; no code, deployment configuration or server state changed. Example release tags must be replaced with reviewed published versions.

### Update 2026-09-27 23:08
- Decisions: Preserve existing deployments; add trusted server-owned mail destinations and opt-in SALSAH installation.
- Implementation: Added optional SALSAH Compose overlay, explicit first-install targets, shared frontend-only update tasks and conditional combined updates. Existing hosts remain opt-in. See docs/salsah-deployment.md.
- Open: Publish immutable compatible releases; perform coordinated initial installation and real DNS/TLS/browser/SMTP acceptance.
- Risks/Assumptions: No server deployment or image publication performed. Initial configuration requires an API restart; frontend-only updates do not.
- Validation: 31 deployment regression tests and Ansible syntax checks passed. Synthetic Compose merge validated; no SSH, provisioning or production execution performed.

# CODEX_LOG

### Update 2026-09-15 01:13
- Decisions: Preserve accepted production publication configuration in the authoritative local deployment input.
- Implementation: Backed up private writer-production/archive-policy.json, added the reviewed publication definition, validated with oldaplib 0.7.20 and verified all other fields unchanged. Confirmed deployment-vars.yml references this file. Updated activation evidence and master context.
- Open: User Git commit for tracked documentation; retain private configuration backup. No further deployment needed for this synchronization.
- Risks/Assumptions: Remote activation/285 visible records evidenced by user output and acceptance; remote full policy not byte-compared. No production writes or secrets committed.

### Update 2026-09-15 00:55
- Decisions: Verify running services and actual host policy mount before production publication activation.
- Implementation: Recorded supplied version/capability evidence and source references in docs/publication-activation-status.md.
- Open: Host mount, running-image checks, coordinated activation and acceptance.
- Risks/Assumptions: One-off image checks do not establish the running API image or identical host policy mounts; no server changes.

### Update 2026-09-15 00:45
- Decisions: Harvester creates private drafts before controlled publication.
- Implementation: TOML template now grants ArchiveMediaEditor DATA_UPDATE; removed generic Editor write and Unknown public grants. Matching harvester release uses generic publication inside the creation transaction.
- Open: Existing VM TOML must be updated separately; routine deployment preserves configuration.
- Risks/Assumptions: Configured account needs publisher membership; no live server changes.

### Update 2026-09-15 00:30
- Decisions: Provide the harvester with the installed access-token signing configuration required by direct oldaplib login.
- Implementation: Compose harvester environment now forwards the access secret, issuer and audience; no additional token secrets exposed.
- Open: Apply the same service configuration to the existing VM; routine version deployment does not copy Compose files.
- Risks/Assumptions: Secret values remain in installed configuration; no secrets printed, no server action or import executed.

### Update 2026-09-15 00:25
- Decisions: Match the harvester configuration to its all-pages CLI contract.
- Implementation: Removed unsupported default_max_pages from the provisioning template; retained page size and query filters.
- Open: Existing VM configuration needs the same one-line removal; routine deploy-vm intentionally preserves installed configuration.
- Risks/Assumptions: New harvester retrieves every result page. No live server changes or harvesting executed here.

### Update 2026-09-11 23:30
- Decisions: Separate routine application releases from infrastructure provisioning. Preserve authoritative installed secrets/Writer settings instead of re-rendering them from potentially stale local files.
- Implementation: deploy-vm now invokes oldap-update.yml; explicit image validation/pull, installed-overlay check, API/tools/harvester store preflights before tag writes, private configuration backup, application-only no-dependency update and API readiness. Added Make comments and routine update guide. Five update/preparation tests pass (including mocked Make dispatch and real Ansible guard test); Ansible syntax and git diff checks pass.
- Open: First real routine update has not been executed. User commits the deployment changes; review make show-versions, especially retained production oldap-app v0.2.4 versus local tags.
- Risks/Assumptions: Existing migrated production installation required. Finish active work before update; running tools/harvester jobs are not replaced. No automatic rollback after partial failure. Default system Python lacked test dependencies; tests passed in the existing API Poetry environment. No server mutation, deployment, secret rotation, ontology or frontend changes.

### Update 2026-09-11 02:29
- Decisions: Accept media service deployment/basic endpoint checks; keep end-to-end acceptance and backup resumption outstanding.
- Implementation: User deployment recap ok=41 changed=8 failed=0. Helper/ingest/export use v0.2.11 and both worker-running assertions pass; image server remains v0.2.1. Mobile worker is created but not running. Independent public curl checks with certificate verification: API v0.2.23 /health 200, mediahelper 0.2.11 /health 200, unauthenticated IIIF probe 401.
- Open: Ordinary-user archive UI, image delivery and small ZIP export acceptance; resume oldap-backup.timer after acceptance. No native CaptureApp changes or SALSAH-2 deployment.
- Risks/Assumptions: Media container state evidenced by deployment output (Docker requires sudo); public endpoints independently checked. Local Python default trust store failed, system curl verified TLS successfully without bypass. Basic health is not full workflow acceptance.

### Update 2026-09-11 02:23
- Decisions: Accept first API-VM activation after successful deployment and live checks; keep media rollout and backup resumption separate.
- Implementation: User activate-vm recap ok=67 changed=1 failed=0; installed-operator/storage checks, API health and export-service authentication passed. Fresh SSH confirms API v0.2.23 healthy, FasnachtsPage v0.1.37 running, writer healthy, oldap-app v0.2.4 retained and GraphDB uptime unchanged. Public API /health returns ok/v0.2.23; backup timer remains inactive.
- Open: Deploy mediahelper/ingest/export workers v0.2.11, verify cross-service and ordinary-user archive workflows, resume backup timer after acceptance. SALSAH-2 remains excluded from deployment.
- Risks/Assumptions: HTTP availability and service login are not complete archive/export/browser acceptance. Media services remain stopped per prior confirmation.

### Update 2026-09-11 02:19
- Decisions: Provide an explicit first-activation Make target that retains private writer/Vault inputs and avoids full-stack/dependency startup.
- Implementation: Added activate-vm sharing preparation inputs; activate phase requires coordination/recovery and bootstrap=false, skips Docker provisioning, checks stopped writers and installed operator, then starts only API/oldap-app/FasnachtsPage with dependencies=false and no orphan removal. Reuses API health/export authentication checks. Fourteen tests, Ansible syntax and Make dry-run pass; actual activation preconditions passed read-only on production (changed=0).
- Open: User executes activate-vm with reviewed pins; inspect health/auth, deploy mediahelper/workers, perform acceptance and resume backup timer.
- Risks/Assumptions: No applications started in this turn. Activation is maintenance-only and rejects a retry with running writers; diagnose partial startup first. Production-specific operator check uses the verified VM config image ID and installed root-only configuration.

### Update 2026-09-11 02:16
- Decisions: Accept production recovery operator installation after successful read-only target checks.
- Implementation: User installer output verifies inventory, operator TLS/durable storage, Docker access, stopped writers, running GraphDB and no gate/recovery barrier; recoveryExecuted=false. Removed exactly the seven expected temporary user-owned install files and empty staging directory on VM. Protected root installation and local private master material retained.
- Open: Coordinated application/media activation with current writer settings and pinned releases; public/API/ordinary-user acceptance, then backup timer resumption.
- Risks/Assumptions: Root verification evidenced by user-supplied installer output. No production recovery drill, database restart or service activation performed. Reinstallation requires restaging the protected bundle.

### Update 2026-09-11 02:14
- Decisions: Install the tested standalone operator without initiating recovery or restarting GraphDB.
- Implementation: Transferred reviewed image to production. Resolved Desktop manifest-ID versus classic-store config-ID difference using export manifest and exact Config/RootFS/OS/architecture comparison; production immutable config ID 7319daf2…16dac. Docker CLI/daemon handshake 29.8.0/29.6.2 passed. Added guarded installer and read-only checker, four checker tests plus two recovery deployment tests pass; shell syntax checked. Private checksummed 0700/0600 bundle staged in VM user home with only operator credential config/public CA, no CA/server keys.
- Open: User sudo installation and target read-only verification; remove staging credential copies after success; coordinated application/media activation and acceptance.
- Risks/Assumptions: Image loaded but operator not invoked; root configuration not yet installed. No gate mutation, database restart or service activation. Installation may leave installed files if final checks fail; differing existing credentials are never overwritten.

### Update 2026-09-11 02:10
- Decisions: Accept production archive migration after independent explicit SELECT verification.
- Implementation: User-run migration reports all checks true, 363 resources/478 changes and two Shared additions. Independent live queries match exact final ACL plan, resource scope, existing roles/memberships/admin grants; verify both archive roles for four reviewed users and recovery role only for rosenth, including hasDefaultDataPermission annotations. Both new properties optional; defaultArchiveUnit maxCount=1, references unbounded. Private verification report saved in BACKUP. Fresh Docker/timer check: writer healthy, API stopped, timer/service inactive, migration container removed.
- Open: Install and verify production recovery operator, coordinated application/media activation and acceptance, then resume backup timer.
- Risks/Assumptions: No additional writes during verification. Initial verification query used resource permission predicate for user membership; corrected to hasDefaultDataPermission, final checks pass. Media metadata/protected graph preservation is evidenced by migration transaction checks; no whole-host rollback or public UI acceptance claimed.

### Update 2026-09-11 02:05
- Decisions: Use a reviewed one-off production migration with exact-plan/release checks, resumable model/role phases and atomic resource ACL update under the durable gate.
- Implementation: Added migration/check/runner modules and operator documentation in FasnachtsPage docs/production-rollout; isolated restore/migrate/retry harness in oldap-setup tests. Final production-backup rehearsal passes all 478 changes/363 resources, two Shared additions, memberships, preserved media metadata and protected model/list graphs; exact second run adds no properties. Four review-drift tests and four planner tests pass; Python/shell syntax checked. Fixture cleanup verified. Credential-free checksummed bundle staged in API VM user home; normal API-image user can read/import it with networking disabled.
- Open: User executes sudo migration runner using existing protected Compose credentials; then live-state verification, recovery operator installation and coordinated activation. Production graph data unchanged in this turn; outage remains active.
- Risks/Assumptions: Initial isolated trials exposed container import/QName/project-IRI comparison issues, corrected before successful full retry. Role/model phases commit separately; uncertain failure requires inspection/recovery, never automatic gate reset. Private evidence in BACKUP/production-migration-rehearsal.json. No media/CaptureApp/frontend runtime changes or Git commits.

### Update 2026-09-11 01:49
- Decisions: Accept successful production preparation and revoke first-bootstrap permission in private deployment inputs.
- Implementation: User play recap: ok=61 changed=15 failed=0. All three writer image storage probes passed, stack startup skipped, final stopped-writer guard passed. Fresh SSH confirms archive-writer healthy, API Exited (0), GraphDB continuously running and backup timer/service inactive. Set external oldap_writer_bootstrap=false; existing owner/AOF guards retained.
- Open: Minimal model/role/ACL migration, separate operator installation, coordinated application/media activation and acceptance. No normal deploy yet.
- Risks/Assumptions: Production maintenance remains active. Prepared configuration is installed but old frontends still running; archive API is not released. Redis provisioning is complete, not application migration.

### Update 2026-09-11 01:46
- Decisions: Fix actual Ansible template escaping before retrying preparation; prior plain-Jinja regression coverage was insufficient.
- Implementation: Replaced escaped nested string with unescaped Docker template assembled in a YAML block scalar. Added real Ansible subprocess regression with fake Docker argv validation, accepting idle infrastructure and rejecting active API. Read-only production include-task run passed (changed=0); ten deployment tests and playbook syntax pass.
- Open: Retry make prepare-vm with reviewed version pins, inspect successful provisioning, disable bootstrap, migrate model/roles/ACLs and activate.
- Risks/Assumptions: User's failed deployment stopped in the first read-only guard (changed=0). Production services remain in maintenance; no provisioning performed by this fix.

### Update 2026-09-11 01:44
- Decisions: Enable reviewed private production writer inputs for first provisioning during active maintenance; preserve oldap-app v0.2.4.
- Implementation: Verified TLS hostname/chain, encrypted Vault marker, private file permissions and operator inventory digest. Locally enabled coordination, compatible-release, recovery and first-bootstrap flags in external deployment-vars.yml. Nine deployment tests and Ansible syntax check pass. Prepared make prepare-vm invocation with explicit release pins.
- Open: User executes Ansible with Vault/become passwords; verify resulting writer health and stopped clients, then disable bootstrap permission. Model/role/ACL migration and operator installation remain pending.
- Risks/Assumptions: No server provisioning executed in this step. Recovery configuration may be installed before its role exists, but API remains stopped. Bootstrap is restricted by the existing provisioning-marker/AOF guards.

### Update 2026-09-11 01:43
- Decisions: Capture final pre-migration database snapshot after coordinated application shutdown.
- Implementation: User stopped API and backup timer; fresh read confirms backup timer/service inactive and only frontends/Caddy/cache/GraphDB running on API VM. User output confirms no per-user cron files. Final full backup with system data stored privately as BACKUP/oldap-production-pre-migration-2026-09-11_01-42-41.tar; archive readable, success marker/system components verified, SHA-256/report retained.
- Open: Writer configuration preparation, minimal model/role/permission migration, coordinated activation and acceptance. Resume media helper/workers, API and oldap-backup.timer only at the coordinated step.
- Risks/Assumptions: Production outage active; no model/data edits yet. Manual/external GraphDB clients are not fenced. Earlier snapshot restore tested; final snapshot archive-validated only. Media services remain stopped per user report.

### Update 2026-09-11 01:41
- Decisions: Preserve retained import evidence and export files after media services stopped.
- Implementation: Downloaded oldap-media-records-6aDCbSM8.tar.gz into private local BACKUP; 10 entries/6 regular files, 23,066 bytes; fully readable, both required directories present, server/local SHA-256 match. Checksum and report retained alongside archive.
- Open: API/timer maintenance and remaining writer checks, final GraphDB backup, migration/activation.
- Risks/Assumptions: Media writers remain stopped per prior user confirmation; API still live. This filesystem backup does not replace the final GraphDB job-state snapshot.

### Update 2026-09-11 01:40
- Decisions: Begin coordinated media-writer maintenance after backup preparation.
- Implementation: User stopped oldap-ingest-worker, oldap-export-worker and oldap-mediahelper on media VM; all report Exited (0). Caddy/imageserver remain running. Pre-stop GraphDB sample showed two IMPORTED jobs and three DELETED exports. Use Docker --timeout instead of deprecated --time in subsequent commands.
- Open: Back up retained import records/export directory, pause API backup timer and remaining writers, final quiescent GraphDB backup, migration/activation. API still running; global maintenance is not yet established.
- Risks/Assumptions: Media service stop verified from user-supplied output, not a fresh privileged query. No forced kill reported. Keep stopped services down until coordinated restart.

### Update 2026-09-11 01:37
- Decisions: Preserve media VM configuration before coordinated maintenance.
- Implementation: Downloaded user-created oldap-media-config-8jRnAiR8.tar.gz to local BACKUP with mode 0600. All 30 archive entries readable; required Compose/Caddy and four service env files present; Caddy configuration/state included. Server/local SHA-256 match; report and checksum stored privately beside archive. User confirms separate media copy on university computer.
- Open: Maintenance/drain of writers, retained import records/job-state coverage, migration and coordinated activation. Media copy freshness/restore not verified; root cron on API VM still unchecked.
- Risks/Assumptions: No service changes. Configuration archive excludes media and import records; no sensitive values printed. Server copy retained.

### Update 2026-09-11 01:30
- Decisions: Inspect media backup coverage and schedulers before pausing writers.
- Implementation: Read-only inspection of both VMs: API/app data directories currently contain no regular files; archived directory structure locally with checksum. Media root is 18 GiB; latest visible manual archive is 2026-08-11. No rosenth crontab on either VM; visible system timers include API oldap-backup at 03:15, no media backup timer. Existing media runbook documents external daily university backup; requested actual scope/success/restore evidence from user.
- Open: External backup confirmation, privileged cron/container/job inspection on media VM, protected media configuration backup, maintenance/migration/start.
- Risks/Assumptions: No service changes. Absence of a VM timer does not disprove hypervisor-level backup. Root/other-user schedules not yet inspected. API data copy was online and empty at inspection, not a fenced snapshot.

### Update 2026-09-11 01:28
- Decisions: Preserve production configuration before maintenance; user performed sudo archive creation.
- Implementation: Downloaded oldap-config-eIiJInLI.tar.gz into private local BACKUP files (0600); read all archive members, verified required Compose/env/Caddy/backup files and GraphDB/Caddy/harvester directories. Local/server SHA-256 match; 66 entries, 240,908 bytes. Checksums and verification report saved alongside archive.
- Open: Media/upload backup coverage, complete scheduler/external-writer inventory and controlled maintenance/migration/start.
- Risks/Assumptions: No service changes. Configuration archive is not a full host/media backup; server copy retained, sensitive contents never printed.

### Update 2026-09-11 01:24
- Decisions: Validate actual backup restoration before production maintenance.
- Implementation: Restored full 01:22 production backup with system data into network-isolated GraphDB 11.3.0, no host ports; queried 14 named graphs/40,782 explicit triples, matched read-only production sample, restarted and rechecked. Disposable container/volume removed; private evidence saved beside backup.
- Open: Protected deployment configuration/media backup, scheduler/writer maintenance, migration and activation acceptance.
- Risks/Assumptions: Production unchanged. Counts verify structural completeness, not bytewise RDF equivalence, user login or application/media behaviour. Restore used local test license.

### Update 2026-09-11 01:17
- Decisions: Separate existing-host configuration preparation from application startup during production migration.
- Implementation: Added guarded prepare phase/Make target loading both private input sets; Docker provisioning and normal startup/HTTP checks skipped; service display now read-only. Compose-label checks before/after preparation reject active writers. Added sequence/limits documentation and two regression tests; nine deployment tests and Ansible syntax check pass.
- Open: Production backup/restore verification, maintenance, private flag review, migration execution, operator installation and coordinated activation/acceptance.
- Risks/Assumptions: No production changes. Checks require external schedulers/writers and manual restarts to remain quiescent; preparation is not an atomic fence. Failed preparation can leave changed configuration. oldap-app retained at v0.2.4 in documented command.

### Update 2026-09-11 01:10
- Decisions: Verify encrypted private input and rehearse actual Docker operator fencing before production installation.
- Implementation: Vault header/mode verified without decryption. Added isolated GraphDB/TLS Redis probe and container client; real open transaction rolls back, committed marker survives, writer removed, barrier enforced, evidence/finish retry and subsequent acquisition pass. 24 recovery tests plus six subtests pass; Black/diff checks pass. All owned fixture resources removed.
- Open: Controlled Ansible preparation/migration/start boundary, production installation and target backup/restore/acceptance. Evidence/limits in operator/rehearsal-2026-09-11.json.
- Risks/Assumptions: Initial unlicensed fixture was rejected and cleaned; successful run mounted existing local test license read-only. No production state/credentials used, no VM reboot or public HTTP/UI acceptance claimed.

### Update 2026-09-11 01:01
- Decisions: Prepare private production TLS/ACL inputs outside Git and a separate socket-authorized operator container; leave actual deployment disabled.
- Implementation: Added no-overwrite private generator, pinned operator Dockerfile and hostname/image/config-guarded launcher. Generated private material locally, validated chain/SAN, permissions, distinct credentials and library inventory digest. Built amd64 operator; CLI/help/Docker handshake, shell syntax and seven writer deployment/recovery tests pass.
- Open: User Vault encryption, full isolated operator fencing rehearsal, phased deployment, production installation and migration. Operator image ID and limits recorded in operator/README.md.
- Risks/Assumptions: No production changes or secrets in Git. Socket authority is exclusive to manual operator. One-year leaf certificate requires renewal; private CA stays off server. No publication or commit.

### Update 2026-09-10 12:10
- Decisions: Complete WR-04 local operational acceptance; enable only the explicitly authorized rosenth operator. Production remains a separate target-specific rollout.
- Implementation: Added native service entry points, startup refusal tests and real isolated GraphDB/native writer fault/restore probe. Production inventory and templates remain unchanged in WR-04. Acceptance: 50 recovery/native, 19 deployment, 49 authentication/Capture transport and 8 frontend tests pass; 10 native and 15 pinned Redis checks pass. Both live/fixture UI flows and builds pass; FP typecheck baseline remains 23 errors/37 warnings, SALSAH is clean.
- Open: Production multi-host/SSH partition, whole-host reboot and independent-storage restore acceptance; native Capture acceptance retains the user's local waiver.
- Risks/Assumptions: Native services must remain foreground and within the reviewed inventory; unmanaged direct writers are maintenance-only. Persistent controller/gate state never expires. No commit, push or production deployment.

### Update 2026-09-10 01:05
- Decisions: Separate normal writer, recovery API and offline operator Redis ACL identities; operational evidence is read-only to the API.
- Implementation: Added optional recovery credentials/role/inventory digest validation across members, API-only secret injection and restricted ACL selectors for Lua key checks. Added deployment tests and detailed offline Docker/SSH maintenance procedure; extended pinned runtime probe for evidence-denial/audited retry.
- Open: Explicit reviewed inventory, compatible rollout and WR-04 target rehearsal/native MacBook control are required before enabling recovery. Operator secrets/configuration remain outside application containers.
- Risks/Assumptions: 16 deployment/auth tests, syntax check and all 15 pinned Redis runtime checks pass; backend suite adds 51 checks. No real inventory, remote deployment, application RDF or running recovery changed. Existing WR-01 and ontology changes preserved.

### Update 2026-09-10 00:40
- Decisions: Complete WR-01 deployment implementation with explicit one-owner/member topology; keep existing environments disabled until coordinated rollout. Use TLS even internally and reject empty-state recreation after provisioning.
- Implementation: oldap-setup adds guarded AOF bootstrap, pinned Redis service/ACL/health, private Docker forwarding firewall, shared policy/endpoint/GraphDB configuration and image preflight for API/tools/harvesters. Deployment contract markers reject accidental disablement/retargeting. Documented raw/model migration bypasses and operator procedure. Evidence: FasnachtsPage/docs/wr-01.
- Open: WR-02 verified recovery/privilege/audit. Full Linux VM reboot and target cross-VM routing remain WR-04/rollout acceptance; no production enablement or release publication.
- Risks/Assumptions: 14 tests, Ansible syntax, generated Compose idempotence, actual TLS/ACL/two-process/persistent restart/cache isolation and Linux namespace firewall checks pass. All owned fixtures removed; application services/data and CaptureApp unchanged.

### Update 2026-09-07 20:36
- Decisions: Keep the Shared initialization asset identical to oldaplib for AS-01; do not deploy or reload live ontology graphs in this step.
- Implementation: Synchronized files/shared.trig to Shared 0.7.0 with only optional folder archive-default/media-reference relationships; updated stable context.
- Open: Coordinate loading with later backend lifecycle/permission changes and accepted rollout.
- Risks/Assumptions: Byte-for-byte comparison with oldaplib passes; only additive ontology terms and version/modified metadata changed. No playbook, environment, role or running-service change.

### Update 2026-08-17 23:14
- Decisions: Treat a running API container as insufficient deployment evidence; the ZIP export service identity must authenticate successfully before a rollout completes.
- Implementation: Added a public API health wait and a secret-safe post-deploy login probe for the Vault-backed export service account, with regression coverage and operational documentation.
- Open: Confirm the production `exporter` account is active and its password matches the Vault, then perform the coordinated production rollout and authenticated export smoke tests.
- Risks/Assumptions: The login probe issues short-lived tokens but does not retain or expose them; home TLS validation remains disabled only for its private Caddy CA, while production certificate validation stays enabled.

### Update 2026-08-17 00:34
- Decisions: Pin the default coordinated deployment to the ZIP-export-capable API and FasnachtsPage releases while retaining Makefile-derived overrides for normal deployments.
- Implementation: Updated `oldap-deploy.yml` defaults to oldap-api `v0.2.20` and FasnachtsPage `v0.1.33`.
- Open: Publish the matching Docker images and deploy the API/frontend and media stacks to home.org.
- Risks/Assumptions: Both release tags contain the previously verified ZIP-export feature commits.

### Update 2026-08-16 23:44
- Decisions: Keep ZIP-export size, retention, and quota policy in non-secret Ansible variables; reserve Vault exclusively for credentials and signing keys.
- Implementation: Rendered seven bounded Phase-3 operating variables into the API container, added deployment preflight ranges and defaults, and extended deployment regression coverage. Nine focused tests and Ansible syntax-check pass.
- Open: Choose any environment-specific overrides after representative load measurement, then deploy and verify SMTP-backed export notification.
- Risks/Assumptions: Pilot defaults are 50 GB, 24 hours, 60 days, 3/20 active jobs and 100/500 GB retained bytes; no live host was mutated.

### Update 2026-08-15 00:20
- Decisions: Wire ZIP-export trust and mail settings through the existing Vault-backed deployment boundary without populating tracked secrets. Require service/download keys to differ from all seven existing JWT purposes and use the canonical FasnachtsPage/media URLs in production.
- Implementation: Added export-service/download secrets, dedicated OLDAP service credentials, media export URL, export mail backend, production preflight, Compose/template rendering, example placeholders, inventory defaults, and deployment regression coverage.
- Open: Populate the four new Vault values, ensure the export service identity exists, publish compatible API/frontend images, and perform the coordinated deployed smoke test.
- Risks/Assumptions: Production continues to use the network-trusted SMTP relay. No real secret or host configuration was changed by this repository edit.

### Update 2026-08-09 23:35
- Decisions: Separate browser-facing media ingest/delivery from API-to-media report retrieval; keep verified HTTPS for both production routes and use home-only internal HTTP instead of distributing Caddy's private CA.
- Implementation: Added `oldap_media_internal_url` to both inventories, Ansible preflight/rendering, Compose, deployment regression tests, and operational/project documentation. Home resolves internally to `http://media.home.org`; production is pinned to `https://media.oldap.org`; the direct-playbook API fallback is v0.2.15.
- Open: Publish and deploy the API release containing `OLDAP_MEDIA_INTERNAL_URL` support, then refresh the existing READY import report on the home test system.
- Risks/Assumptions: HTTP is restricted to server-to-server traffic between the trusted home test VMs. Browser upload capabilities and persisted public media delivery URLs remain HTTPS; production preflight rejects any noncanonical internal media URL.

### Update 2026-08-08 23:16
- Decisions: Extend the existing deployment boundary with the three purpose-specific ZIP-import keys and a dedicated import identity; keep import links on FasnachtsPage and direct binary/report traffic on the media host.
- Implementation: Wired all import secrets, credentials, URLs, and mail backend through Vault-backed Ansible rendering and Docker Compose; strengthened preflight to require seven distinct keys; pinned direct-playbook defaults to API v0.2.13 and FasnachtsPage v0.1.28; added production inventory contracts, examples, tests, and documentation.
- Open: Add the five new Vault variables locally, verify them through Ansible preflight, and deploy only after GraphDB backup plus the explicit ontology migration plan.
- Risks/Assumptions: `make copy-trigs` updates deployment source files but does not mutate an existing GraphDB repository; the import OLDAP identity must exist and have its intended project-neutral permissions before cutover.

### Update 2026-08-04 15:13
- Decisions: Keep the unauthenticated, network-trusted UniBasel SMTP relay settings outside Vault and scope them to production; retain console delivery for home/default deployments.
- Implementation: Pointed production reset links to `https://fasnacht.digital`, configured `smtp.unibas.ch:25` with STARTTLS and the verified sender, rendered and forwarded all API mail variables, added a production preflight assertion, regression coverage, and synchronized deployment documentation.
- Open: Run `make deploy-vm`, request a fresh password-reset message, verify inbox delivery and link host, and complete one password change.
- Risks/Assumptions: The UniBasel relay continues to trust the production host by network location and accept `lukas.rosenthaler@unibas.ch`; SMTP acceptance alone does not guarantee inbox placement.

### Update 2026-07-24 00:50
- Decisions: Keep `api.oldap.org` as the FasnachtsPage API and permit the canonical cross-site `fasnacht.digital` frontend to use cookie-backed refresh without changing DNS or frontend API routing.
- Implementation: Added a production-only `Secure=true`, `SameSite=None` refresh-cookie override, a deployment preflight assertion, inventory regression coverage, and synchronized operational/project documentation; home and local environments retain `SameSite=Lax`.
- Open: Deploy production manually, sign in again, and verify that the login response sets `SameSite=None` and that a reload sends `oldap_refresh` to `/admin/auth/refresh` in every supported browser.
- Risks/Assumptions: Browsers or privacy modes that fully block third-party cookies can still reject this cross-site session despite `SameSite=None`; exact credentialed CORS and API Origin checks remain required.

### Update 2026-07-23 17:53
- Decisions: Treat the first split-token production rollout as a coordinated API, browser-client, and media-stack maintenance window; prevent direct playbook use from falling back to a pre-auth API image.
- Implementation: Raised the playbook fallback to `oldap-api:v0.2.10`, added `fasnacht.digital` to production API CORS, blocked production clients older than refresh-capable `oldap-app:v0.2.4`, documented joint cutover/rollback gates, and added focused deployment regression checks.
- Open: Release a refresh-capable `oldap-app` image and validate the encrypted Vault plus live end-to-end login, refresh, upload, asset, and IIIF flows during deployment.
- Risks/Assumptions: The legacy and split-token stacks have an unavoidable brief incompatibility window; the same access/media keys must reach both deployment hosts.

### Update 2026-07-17 23:08
- Decisions: Work around the current Ansible/sudo-rs password-prompt incompatibility only on the Ubuntu 26.04 home VM rather than changing its system-wide sudo alternative or weakening sudo authentication.
- Implementation: Set `ansible_become_exe=/usr/bin/sudo.ws` in `oldap_home` and documented why the host-specific override is required; production continues using Ansible's default Become executable.
- Open: Re-run `make deploy-home`; remove the override after the control-node Ansible release supports sudo-rs reliably.
- Risks/Assumptions: Ubuntu's supported classic sudo executable exists at `/usr/bin/sudo.ws`, as provided alongside sudo-rs on Ubuntu 26.04.

### Update 2026-07-17 22:58
- Decisions: Replace the retired Rosy deployment identity with a home-VM environment that mirrors production under `*.home.org`, while leaving `deploy-vm` and `oldap_prod` unchanged.
- Implementation: Renamed the local Make targets and inventory group to `deploy-home`, `soft-reset-home`, and `oldap_home`; connected through `api.home.org`; updated local Caddy routes and OLDAP public URLs for API, app, GraphDB, Fasnacht, and the separately deployed `media.home.org`; retained existing `/srv/storage` paths.
- Open: Deploy the separate local media-server stack and ensure clients trust Caddy's internal CA for local HTTPS.
- Risks/Assumptions: Local DNS maps `api.home.org`, `app.home.org`, `graphdb.home.org`, and `fasnacht.home.org` to this VM and will map `media.home.org` to the separate media deployment; the SSH user remains `rosenth`.

### Update 2026-07-16 22:59
- Decisions: Use the single protected OLDAP Vault file as the default authentication source for test and production deployments while retaining command-line overrides.
- Implementation: Pointed the Makefile at `$HOME/ProgDev/OLDAP/auth/auth.vault.yml`, enabled `--ask-vault-pass` by default, quoted the extra-vars file argument, improved the missing-file error, and synchronized deployment documentation.
- Open: Run the desired `make deploy-rosy` or `make deploy-vm` target and enter the Vault and sudo passwords when prompted.
- Risks/Assumptions: The shared Vault file exists on the Ansible control machine and contains all required, mutually distinct purpose-specific JWT keys plus valid OLDAP service credentials.

### Update 2026-07-15 17:56
- Decisions: Treat media capabilities as a fourth independent JWT purpose and share only the corresponding access/media keys with the media deployment through ignored vars or Vault.
- Implementation: Added media secret and TTL rendering to the API service, pairwise preflight validation across access/refresh/media/reset keys, example secret inventory, and operational documentation for matching the media-server configuration without committing values.
- Open: Populate `oldap_media_jwt_secret` with a new value and provide the same access/media pair to the separate `oldap-mediaserver` deployment vars before rollout.
- Risks/Assumptions: The two deployment repositories do not synchronize secrets automatically; operators must deliberately source both from the same protected secret store.

### Update 2026-07-15 17:34
- Decisions: Complete authentication work package 5 with Ansible-supplied out-of-tree secrets, exact inventory origins, Flask-owned credentialed CORS, and deployment-time failure for incomplete configuration.
- Implementation: Replaced retired `OLDAP_JWT_SECRET` wiring with distinct access/refresh/password-reset keys, token/cookie settings, auth service credentials, and password-reset configuration across inventory, environment template, and Compose. Added ignored/example secret vars, preflight assertions, root-only `.env` rendering, resolved Compose validation, Make integration, and operational documentation; removed Caddy wildcard preflight handling and tracked legacy secret literals.
- Open: Populate `auth-secrets.yml` or an external Vault file with newly generated keys and service credentials before the first deployment; production SMTP remains console-backed until mail variables are deliberately configured.
- Risks/Assumptions: Existing committed legacy JWT values remain visible in Git history and must be treated as compromised; production authenticated browser origins are `app.oldap.org` and `fasnacht.oldap.org`, not the cross-site public `fasnacht.digital` domain.

### Update 2026-06-28 17:05
- Decisions: Use the harvester package version, not the Git release tag, for the Docker image tag propagated into production deployment.
- Implementation: Changed `HARVESTERS_VERSION` in the deployment Makefile from `git describe --tags --abbrev=0` to `poetry version -s`, matching `oldap-harvesters` Docker tags such as `0.1.1`.
- Open: Re-run `make deploy-vm` so `/opt/oldap/compose/.env` receives the corrected `OLDAP_HARVESTERS_TAG`.
- Risks/Assumptions: Assumes `oldap-harvesters` continues publishing Docker images without a leading `v`, while other OLDAP images keep their existing tag conventions.

### Update 2026-06-27 16:00
- Decisions: Keep `oldap-harvesters` aligned with `oldap-tools` for OLDAP library cache access inside the Compose network.
- Implementation: Added `redis` as a dependency of the harvester job and passed `OLDAP_REDIS_URL=redis://redis:6379` so `oldaplib` does not fall back to `localhost:6379` inside the container.
- Open: Re-render/deploy `/opt/oldap/compose` on the VM so the updated service definition and `.env` are both present before the next production run.
- Risks/Assumptions: Assumes the shared Compose `redis` service is the intended cache backend for harvester-side `oldaplib` reads, matching `oldap-api` and `oldap-tools`.

### Update 2026-06-16 23:56
- Decisions: Deploy `oldap-harvesters` as a no-restart Docker Compose job in both `tools` and `harvesters` profiles so it remains analogous to `oldap-tools` while allowing targeted harvester runs.
- Implementation: Added the Compose service, harvester image tag/env paths, Ansible host directories/config rendering/optional Vault-backed secret writes, `templates/harvesters.toml.j2`, Makefile tag propagation, group defaults, and README/context documentation.
- Open: Provide `oldap_harvesters_europeana_api_key` and `oldap_harvesters_oldap_password` via Ansible Vault or create `/srv/storage/oldap-data/oldap-harvesters/secrets/europeana.key` and `oldap.password` manually before running the job.
- Risks/Assumptions: Assumes the harvester image entrypoint accepts `--config /app/harvesters.toml --write-oldap`, that `user_id = "rosenth"` is the intended default unless overridden, and that a world-writable log directory is acceptable for container UID compatibility.

### Update 2026-05-31 23:20
- Decisions: Treat the production deployment render as still open because Ansible could not reach the server.
- Implementation: Validated the cleaned inventory and production host variables; ran the production deployment command, but SSH to `dhlab-oldap.dhlab.unibas.ch:22` timed out before facts were gathered.
- Open: Re-run `ansible-playbook -i inventory.ini oldap-deploy.yml -e oldap_api_tag=v0.2.4 -e oldap_app_tag=v0.2.2 -e oldap_tools_tag=v0.3.5 -e fasnachts_page_tag=v0.1.18 -l oldap_prod` once the server or network path is reachable.
- Risks/Assumptions: No remote files were changed during the failed deployment attempt.

### Update 2026-05-31 23:18
- Decisions: Keep only underscore-based Ansible inventory groups to avoid invalid group-name warnings and duplicate host definitions.
- Implementation: Removed hyphenated duplicate groups from `inventory.ini`; moved shared GraphDB/Caddy defaults into `[oldap:vars]`; set production `public_upload_url` to `https://media.oldap.org/upload` and aligned `public_iiif_url` with `https://media.oldap.org`; updated Makefile limits to `oldap_test` and `oldap_prod`; added project context files.
- Open: Re-run the production deployment so `/opt/oldap/compose/.env` is rendered with the corrected production media URLs.
- Risks/Assumptions: Assumes `media.oldap.org` is the intended public IIIF/media host for production.

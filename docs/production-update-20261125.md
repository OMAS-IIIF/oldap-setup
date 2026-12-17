# Production update — 2026-11-25

oldap.org runs API/identity 1.2.6 with oldaplib 1.2.5 and Jena service
1.2.5/Fuseki 6.3.0. Harvester 0.1.17 standard/OCR is selected for future jobs.
oldap-app 0.2.11 and FasnachtsPage 0.1.54 were already current and retain their
containers. Production has no installed tools Compose service; the requested
1.2.3 image is recorded but no new service was provisioned.

The exact Home-accepted release was applied through the production maintenance
lock and controlled two-host drain. Service hashes, backend/API readiness and
image selections passed. The owner, API and identity were the only recreated
containers; media containers retained their IDs. Rollback selections were
saved before changes. No imports, ontology migrations or business-data writes
were performed. Home was not changed.

Live API version/health and public title/extracted-text fulltext checks pass.
Seven frontend pages return HTTP 200 without JavaScript exceptions; the archive
loads 1,104 entries (666 media, 423 objects, 15 events). Final plan
shows the service and all installed image selections unchanged. The maintenance
lock is released and recovery resumed. Backup daily at 03:15 and harvesting
Sunday at 05:00 Europe/Zurich remain unchanged; neither job was started.

See [receipt](production-update-20261125-results.json),
[selection](../releases/production-20261125.json) and
[application rollback](../releases/production-20261125-rollback.json).
Reapply with `make deploy-release-vm` using these explicit image inputs,
`releases/jena-service-1.2.5.json` and the Home-accepted service artifact.
Use the existing protected production become-vars file.

Application rollback uses the ordinary image-only `deploy-vm` target. A service
rollback requires the coordinated workflow with the previous 1.1.0 artifact;
never copy old environment state over later application selections. Private
receipts: `/opt/oldap/compose/service-update-1vnvdtn3/selection` and
`/opt/oldap/compose/routine-update-20261125T213409766363Z`.

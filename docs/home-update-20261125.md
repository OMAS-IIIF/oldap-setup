# Home update — 2026-11-25

Home runs API/identity 1.2.6 with oldaplib 1.2.5 and Jena service 1.2.5/Fuseki
6.3.0. Harvester 0.1.17 standard/OCR is selected for subsequent calls.
Tools 1.2.3, oldap-app 0.2.11 and FasnachtsPage 0.1.54 were already current
and retain their image selections. Production was not changed; no import,
ontology migration or business-data write was performed.

API 1.2.6 images were published from their previously accepted frozen bundle.
The new Jena artifact has the same runtime/source hashes as the Fuseki 6.3.0
artifact tested with that API; only its service version/file name differs.
The full-service updater drained both hosts, switched the verified release
mount against the existing dataset, verified readiness and reopened ingress.
Its image phase then changed only API/identity and both harvester selections.
API, identity and the Jena owner are the only replaced containers.

Verification: 41 deployment regression tests; native AMD64 Kraken succeeds in
21.58 seconds with 39 lines, matching the ARM64 text hash. Live API versions,
backend health and public title/extracted-text fulltext queries pass. Seven
frontend pages return HTTP 200 without JavaScript exceptions; the archive loads
1,103 entries (666 media, 422 objects, 15 events). Final plan shows
the service and all six image selections unchanged. No harvesting was started.

See [receipt](home-update-20261125-results.json),
[selection](../releases/home-20261125.json) and
[service manifest](../releases/jena-service-1.2.5.json).
Reapply with `make deploy-release-home` and explicit `RELEASE_FILE`,
`JENA_SERVICE_MANIFEST` and `JENA_SERVICE_RELEASE` pointing to those inputs
and the `jena-service` directory in the private evidence bundle recorded in
the receipt. Use the existing protected Home become-vars file.

Application rollback: pass `releases/home-20261125-rollback.json` to the ordinary
image-only `deploy-home` target. Service rollback requires the coordinated
service workflow with the retained previous 1.1.0 artifact/manifest; never
restore its environment over subsequent image changes. The previous selection
is retained at `/opt/oldap/compose/service-update-4269172q/selection`, and the
application rollback receipt at
`/opt/oldap/compose/routine-update-20261125T135811356591Z`.

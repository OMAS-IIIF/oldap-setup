# Production release, 2026-11-27

Production uses the exact Home-accepted [image selection](../releases/production-20261127.json) and [Jena service manifest](../releases/jena-service-1.2.6.json). API/identity 1.2.7, oldaplib and Jena 1.2.6, FasnachtsPage 0.1.57 and harvester 0.1.18 standard/OCR passed verification. Tools 1.2.4 is available on demand on the production host.

The original staging folder returned HTTP 200 and the expected image with the production API service account. A browser-only injected 503 exercised retry, empty folders and navigation. Public archive counts and fulltext checks passed. The repeat plan reported no pending changes for installed components. Recovery resumed and backup/harvest timers are active.

The initial recovery lock collision occurred before drain. Operators verified the API and backend, released the first attempt’s lock and completed the coordinated retry. The [receipt](production-update-20261127-results.json) records health checks, immutable references and remote rollback paths. For full rollback use the [prior image selections](../releases/production-20261127-rollback.json) and verified Jena 1.2.5 distribution with the [previous manifest](../releases/jena-service-1.2.5.json).

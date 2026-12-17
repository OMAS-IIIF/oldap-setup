# Home stack release, 2026-11-27

Home runs API and identity 1.2.7, oldaplib and Jena service 1.2.6, and FasnachtsPage 0.1.57. The selected batch images are tools 1.2.4 and harvesters 0.1.18 (standard and CPU OCR). The final release plan reports the service and all six application selections current.

The Home API service account retrieved the affected staging folder and its expected image `002.jpg`. Chromium exercised a simulated 503, retry and folder switch on the deployed frontend. The public archive showed 1,103 entries before and after deployment. Title and extracted-text searches returned results. The native AMD64 OCR smoke recognized 39 lines and reproduced the reference text hash.

The [verification receipt](home-update-20261127-results.json) includes immutable registry references and remote rollback receipts. Use the Home-only full-service workflow with the [release selection](../releases/home-20261127.json) and [Jena manifest](../releases/jena-service-1.2.6.json). To return to the preceding release, use the [previous Home selections](../releases/home-20261127-rollback.json), verified 1.2.5 service distribution and [previous manifest](../releases/jena-service-1.2.5.json).

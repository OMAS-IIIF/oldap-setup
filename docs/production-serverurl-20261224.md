# Production media server URLs, 2026-12-24

The [API selection](../releases/production-serverurl-20261224.json)
applies oldap-api commit `00efa47` to the [Production position image](production-position-20261224.md).
Only the ZIP import repository module changes. API 1.2.21 and oldaplib
1.2.16 keep their package versions. Identify the image by registry digest.

Follow the [server URL procedure](home-serverurl-20261224.md#data-procedure)
in the Production API container. The reviewed export contains 811 URLs,
including 106 staging and two archive strings requiring conversion.
The rehearsal rolled back to a byte-identical inventory. Require the same
SHA-256 under the writer lock. Protected receipts and exports reside in
`~/Library/Application Support/OLDAP/releases/20261224-production-serverurl/`.

For image recovery, select the [previous pin](../releases/production-serverurl-20261224-rollback.json)
as the absolute RELEASE_FILE for make plan-vm and make deploy-vm under the
[routine workflow](routine-production-updates.md). Check make plan-release-vm
before and after. Rollback preserves corrected data but removes the ZIP
import correction. Inspect uncertain commits before retrying.

## Verification

- The candidate passed 68 import tests and five isolated Jena checks.
  Only oldap-api and oldap-jena-identity restarted. The full plan
  verified Jena 1.2.16 and every installed pin. Optional tools remained
  absent. Compose backup `/opt/oldap/compose/routine-update-20261224T001242821463Z`.
- The installed import serializer and validation query handled a synthetic
  folder, IIIF image and PDF in an isolated transaction. Missing,
  conflicting and mistyped literals were detected. A separate read
  confirmed the graph was absent after abort. No ZIP was uploaded.
- Exactly 108 datatypes changed. All 811 URL strings, 16,702 other
  statements and the position inventory matched the backups. A repeat
  rehearsal found zero changes.
- Desktop and mobile-emulated Chrome returned 1,402 public records
  and five 3D cards, matching the desktop baseline.

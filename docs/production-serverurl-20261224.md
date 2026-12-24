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

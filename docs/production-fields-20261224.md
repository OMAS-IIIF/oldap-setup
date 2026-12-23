# Production archive media fields 0.1.74, 2026-12-24

The [scoped selection](../releases/production-fields-20261224.json) updates
FasnachtsPage only. The AMD64 image uses the checksum-verified
[Production 0.1.73 source](production-editor-20261223.md) with the runtime
delta from FasnachtsPage commit `f4754916359e502cfc9dac6eeb2e6c55337a36ca`.
Tracked source files, assets, messages and package manifests matched the
pushed checkout. The protected controller directory
`~/Library/Application Support/OLDAP/releases/20261224-production-fields/`
holds build inputs, checksums, test results and release receipts.

## Recovery

Check the complete plan with make plan-release-vm. Use the absolute
[rollback selection](../releases/production-fields-20261224-rollback.json)
as RELEASE_FILE for make plan-vm and make deploy-vm following the
[routine update workflow](routine-production-updates.md). Verify the
complete plan and archive UI again. Image rollback preserves saved data.

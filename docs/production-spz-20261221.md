# Production Gaussian splatting release, 2026-12-21

The [web selection](../releases/production-spz-20261221.json) extends the
[Production GLB build](production-glb-20261221.md) based on FasnachtsPage
0.1.72. Identify the build by digest. The API and identity service stay on
the installed 1.2.21 build. No schema, Jena, proxy or SIPI changes are needed.

Keep the controller receipts under
`~/Library/Application Support/OLDAP/releases/20261221-production-spz/`
and the sibling `20261221-production-spz-media/`. See
`oldap-mediaserver/docs/spz-validation.md` for media pins and locked recovery.

## Recovery

Stop new selections with the retained `gate.py` via Ansible script on
`dhlab-oldap` with Python 3 and become. Pass `disable` and the installed
frontend digest reference. Reload clients. Stop direct writes separately
with `SPZ_UPLOADS_ENABLED=false` on the media helper. Keep the GLB switches
and both SPZ readers. Verify authorized reads and denied new uploads.
To resume, check delivery, enable the media helper first and run the web
gate with `plan` then `enable`, each with the installed pin.

Use the [previous frontend pin](../releases/production-spz-20261221-rollback.json)
only if no stored records require SPZ. Follow the
[routine update procedure](routine-production-updates.md) with the scoped
release file, review the plan for drift before apply, then verify the full
release including Jena. Preserve all existing media and permissions.

## Acceptance

- An authenticated direct upload received 403 with the media switch off.
  With uploads enabled the synthetic three-strand spiral was stored privately.
  Closing the gate preserved authorized reads of both 16,236-byte SPZ copies
  and two JPEGs. Anonymous search excluded the record and both API lookups
  and four media requests returned 404.
- The web update restarted only `fasnachts-page`. The previous selector
  and image overrides are in `/opt/oldap/compose/routine-update-20261221T224321740169Z`.
  289 frontend tests, targeted ESLint, build, AMD64 browser smoke and 36
  setup tests passed. The existing Svelte baseline is 22 errors and 30 warnings.
- Anonymous publication raised total hits from 1,402 to 1,403 and 3D hits
  from five to six. Chrome 152 on desktop and emulated 390 × 844 touch
  requested the model once on activation. Both rendered the spiral and
  passed orbit, zoom, reset, back navigation and viewer disposal.
- 12 preflights passed before and during publication. All 96 signed and
  unsigned GET, HEAD and partial requests passed. Among tested origins
  only https://fasnacht.digital received CORS permission. Invalid tokens
  returned 403 for all four variants. Natural token expiry and physical
  iPhone performance were outside this production smoke test.
- With the media switch enabled, the web gate added only
  `PUBLIC_SPZ_UPLOADS_ENABLED=true` via `spz-production-compose.yml`.
  The selector backup is `/opt/oldap/compose/spz-gate-bgqqi58z/.env`.
  Both browser tests passed again with both formats enabled. The full
  release plan confirmed all seven pins and Jena 1.2.16.
- Reviewed return to the existing BMG top folder restored private access.
  Guarded discard matched the synthetic record and asset with no pending
  cleanup. Even previously authorized paths were unavailable. The asset
  directory and synthetic provider were absent. Both browser sizes returned
  to 1,402 hits with the same five GLB identifiers and zero SPZ records.

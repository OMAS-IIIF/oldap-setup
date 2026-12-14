# Home session release, 2026-12-14

[Home pins](../releases/home-session-20261214.json) select API/identity 1.2.15, FasnachtsPage 0.1.67, oldap-app 0.2.13 and standard/OCR harvesters 0.1.24. Tools remain at 1.2.8. Python consumers use oldaplib 1.2.14. Both published PyPI checksums matched the release record.

The dedicated Home media playbook activated mediahelper 0.2.18 for the helper, ingest, export and mobile workers. All four reported running with the same image. Public media health reported 0.2.18 and the installed library reported 1.2.14.

The routine application plan changed only the intended components. The final plan showed no further changes. API, identity and both web applications matched their new digests. Jena, Redis, Caddy and SALSAH retained their container IDs. API health reported Jena reachable. The public login page, cookie-free anonymous login, staging route, app and public archive passed smoke checks. Chromium displayed 376 archive results and first-page records. Authenticated expiry was tested with simulated sessions only.

The Home preview overlay now uses the standard harvester digest. Its runner hash was unchanged, writes remain disabled and the final plan matched. The offline OCR sample matched the previous 171-byte output. No imports, data migrations or schedule changes were performed.

## Rollback

Use the [previous pins](../releases/home-session-20261214-rollback.json) with the [routine Home plan and apply](routine-production-updates.md). The separate KIMnet preview backup is in `/opt/oldap/compose/home-kimnet-update-kfi_tej5`. Restore the previous standard pin through the guarded preview workflow. Keep writes and scheduling disabled.

Use the media repository's `ansible/update-jena-home.yml` limited to `media.home.org` with the appropriate `jena_mediahelper_image` while API is available for worker drain.

- Current image `lrosenth/oldap-mediahelper:v0.2.18@sha256:5ab58530634c5baa53d90157080041ec44ad195348cd352b0e9ca2bad725f569`
- Previous image `lrosenth/oldap-mediahelper:jena-0.2.17-rc1-a7b5d97ba17b-amd64@sha256:a1f9b384929050910e13db74bacc876add2f7cb750f1f6531e10fd341bac3ecf`

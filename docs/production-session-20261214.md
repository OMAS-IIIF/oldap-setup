# Production session release, 2026-12-14

Promoted the [Home-tested images](home-session-20261214.md) to Production using [scoped pins](../releases/production-session-20261214.json). API/identity 1.2.15, FasnachtsPage 0.1.67 and oldap-app 0.2.13 match the selected digests. Both harvester selectors already matched 0.1.24. No tools service is installed. The final routine plan reported zero changes. Jena, Redis, Caddy and SALSAH kept their container IDs. Backup and harvest schedules were unchanged.

The media host uses digest-only references. A bounded image replacement compared the complete resolved Compose configuration, allowing only four image changes. With API available and the maintenance and recovery locks held, the helper and workers drained without forced termination. The helper and ingest, export and mobile workers now run mediahelper 0.2.18. SIPI and media Caddy retained their IDs. API and mediahelper both reported oldaplib 1.2.14. Monitor media host `/var`, which had about 1.1 GB free after activation. Previous images were retained.

API and media health passed, including Jena connectivity. Both archive selection endpoints advertised GET. App, staging and archive administration returned HTTP 200. Anonymous Chromium loaded login without setting a refresh cookie and displayed the first archive records among 1,451 results. Authenticated expiry and edits were not exercised on Production.

## Rollback

Use the [previous application pins](../releases/production-session-20261214-rollback.json) with the [routine production plan and apply](routine-production-updates.md). The private application backup is `/opt/oldap/compose/routine-update-20261214T213133237082Z`.

For media rollback, keep API available for mobile drain. Under the same maintenance and recovery locks, compare installed Compose against the private backup at `/opt/oldap-mediaserver/compose/session-update-vg73urd7/docker-compose.yml`. Require only the four mediahelper image differences. Drain helper and workers, restore the original image selection and recreate only those four services. Verify worker states and public media health.

- Active image `lrosenth/oldap-mediahelper@sha256:5ab58530634c5baa53d90157080041ec44ad195348cd352b0e9ca2bad725f569`
- Previous image `lrosenth/oldap-mediahelper@sha256:a1f9b384929050910e13db74bacc876add2f7cb750f1f6531e10fd341bac3ecf`

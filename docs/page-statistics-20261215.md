# Page statistics release preparation, 2026-12-15

Scope: API and identity 1.2.16 (oldaplib 1.2.14) and FasnachtsPage 0.1.68. No Jena, Redis, ontology, job, media or schedule changes. The images alone leave statistics disabled. Home is the first target. Production requires separate promotion after Home acceptance.

## Release and plan

1. Use the accepted image IDs from the local release directory `~/Library/Application Support/OLDAP/releases/20261215-statistics`. Publish the API through the [bundle workflow](image-build-workflow.md) using its `api` subdirectory. Publish the tested web index as `lrosenth/fasnachts-page:v0.1.68` after checking the local revision label and both architectures against `web.json`. Do not replace existing release tags or latest.
2. Verify both registry indexes and their amd64/arm64 manifests. Write only the verified registry digest references under keys `api` and `fasnacht` in a new scoped release JSON. Keep `current.json` unchanged. A local image ID is not a registry pin.
3. Run `make plan-home RELEASE_FILE=/absolute/path/to/pins.json`. Require the previous references in [Home rollback](../releases/home-statistics-20261215-rollback.json) and exactly three selected services (oldap-api, oldap-jena-identity, fasnachts-page). Reconcile drift before proceeding. Follow the [routine update](routine-production-updates.md) for image activation. For Production use the same accepted pins with plan-vm and deploy-vm and verify [Production rollback](../releases/production-statistics-20261215-rollback.json).

## Separate opt-in configuration

The routine updater validates image-only changes. After the release is healthy, use a separate maintenance step, preserving the installed maintenance, recovery and batch locks and draining application writers. Do not replace the installed Compose files.

- Under /opt/oldap/compose, install [the overlay](../page-statistics-compose.yml) as page-statistics-compose.yml. Install exactly one policy as page-statistics/sites.json, either [Home](../config/page-statistics/home.json) or [Production](../config/page-statistics/production.json). Keep the policy directory root-owned and readable by the API (UID 100, GID 101). Verify the site's exact origins against Caddy and the API CORS allowlist. No wildcards.
- Provision /srv/storage/oldap-data/page-statistics as a private persistent directory owned by 100:101, mode 0700. Preserve any existing SQLite database. Back it up using a SQLite snapshot or with writers stopped. Keep test and production counts separate during data synchronisation. The shared Jena snapshot includes the entire statistics directory when present, even after disabling the overlay. It checks mount coverage before downtime and archives SQLite after stopping the API.
- Home counts countries as unknown. Production requires the [DB-IP file and verified Caddy peer](production-statistics-20261215.md) before activation. Restart API workers after policy changes.
- Back up the exact .env privately. Compare resolved Compose configurations in memory with and without the additional overlay. Only the two environment keys and two bind mounts in the overlay may change. Retain all image pins, other selectors and batch files. Append the overlay to the core COMPOSE_FILE selection only, keeping every installed file. Recreate only oldap-api and fasnachts-page in order with --no-deps --wait. Verify health and unchanged infrastructure IDs. Do not print expanded Compose output.

## Acceptance and rollback

On Home check that a public archive navigation increments the daily total once, filters leave it unchanged, and the monthly CSV agrees. Check that an ordinary account cannot read reports. Verify counts survive an API restart in a maintenance window. Monitor storage and rate-limit public writes at the proxy. No individual visitor counts are available.

If activation fails, restore the private pre-overlay selector with locks held and recreate only the affected application services. Leave the data directory intact. To revert the images as well, use the corresponding scoped rollback file with the routine plan and deploy commands. Recheck API health, anonymous reading and the unchanged infrastructure.

## Local acceptance

- API commit `d7d222a`. Each architecture passed 119 installed-image tests including both host policies, dependency checks and isolated Jena 1.2.9 transaction, network and restart checks. The complete service manifest matched. Both architectures resolved identical dependency lists, including maxminddb 3.3.0. The build resolved nine other dependency updates compared with 1.2.15. See deps-15 and deps-16 in the local release directory.
- Frontend commit `f7dd4c5`. Local tag `lrosenth/fasnachts-page:local-0.1.68-f7dd4c5bdd31`, local index `sha256:ec7eefaac587da71a1bebace9ef519029d443e5edafe261921d58391eaca7bac`. Both architectures served all seven smoke-test routes. Chromium checked collection, permissions, reporting, export and disabled operation against the ARM64 container with intercepted API responses.
- 22 setup tests passed, including Compose resolution on an isolated fixture. No live deployment plan, server changes or registry publication performed.

## Home deployment, 2026-12-15

Published both versioned multi-platform images, verified AMD64 and ARM64 manifests and retained latest. [Home digest pins](../releases/home-statistics-20261215.json) replaced only API, identity and FasnachtsPage. The final image plan showed no changes. Jena, Redis, Caddy and SALSAH retained their IDs. The installed Home policy matches the frontend origin and uses the private persistent statistics directory. No GeoIP database is configured.

Two intentional browser views (landing, stories) produced one direct and one internal count. Query change, login and denied admin navigation added no views. Anonymous report access returned HTTP 401. The two counts survived an API-only restart. API 1.2.16 reports Jena reachable. Authenticated dashboard and CSV were tested locally with fixtures only.

Private pre-overlay selector backup: /opt/oldap/compose/statistics-backup-3dsbzyaa/.env. Routine image backup: /opt/oldap/compose/routine-update-20261214T232558540506Z. Before restoring selectors check for subsequent deployment changes. Use the Home rollback pins above and preserve accumulated data. Production remains unchanged.

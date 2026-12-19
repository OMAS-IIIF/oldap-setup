# Routine Jena application updates

The shared workflow is implemented in `oldap-jena-update.yml` and
`scripts/update-jena-applications.py`. It supports the installed home overlay
layout and consolidated production layout. See the [Home verification](page-statistics-20261215.md)
and [production verification](production-holdings-20261218.md).

## Commands

Run from `OLDAP/oldap-setup`:

```sh
make show-release
make show-release-home
make plan-home
make deploy-home
make plan-vm
make deploy-vm
```

Planning reads the installed Compose configuration and prints current/desired
image references. It does not pull images, change installed configuration or
start containers. Ansible transfers its temporary script as usual. Both modes
need the existing SSH/sudo access; no local Vault or server secrets are copied
into Git. Use the normal sudo prompt, or an existing protected Ansible vars file
via `ANSIBLE_BECOME_ARGS`. Do not put a password into Make variables/commands.
Home's sudo implementation is selected by inventory; it is not forced onto
production. Exactly one host must be selected. Ansible `--check` is rejected;
use the explicit plan targets instead.

## Release selection

Production uses [current.json](../releases/current.json) and Home uses
[current-home.json](../releases/current-home.json). Inspect them with
`make show-release` and `make show-release-home` respectively.
The same host selection applies to full service releases.

The 2026-12-18 production selection includes FasnachtsPage 0.1.70 and both
harvester variants at 0.1.25. Home retains 0.1.68 and 0.1.24. Before promoting
the new writer to Home, install the three optional ArchiveObject properties
and review existing records separately. The [KIMnet overlay](kimnet.md#updating-an-installed-image)
has its own selector. Image-only updates do not migrate data.

An explicit `RELEASE_FILE` overrides the default. Omitted components retain
their current versions. Record the accepted registry digests separately
for each environment.

A custom file can select just one component:

```json
{"api": "lrosenth/oldap-api@sha256:REPLACE_WITH_VERIFIED_64_HEX_DIGEST"}
```

```sh
make plan-home RELEASE_FILE=/absolute/path/release.json
make deploy-home RELEASE_FILE=/absolute/path/release.json
```

Allowed keys: `api`, `app`, `fasnacht`, `tools`, `salsah`, `harvesters`,
`harvesters_ocr`. API also selects its identity consumer. Only approved repository
names and immutable SHA-256 references are accepted; mutable tags/latest are not.
Absent optional components are reported as `not-installed`; no new service is
provisioned. In particular production currently has no persistent tools service.
`make show-versions` remains repository information, not deployment selection.
Legacy `API_VERSION=...` and related command-line overrides are rejected for these
four targets rather than silently deploying a different release.

## What apply does

1. Acquire installed coordination locks without waiting. The namespace-recovery
   lock is always required. The backup/harvester lock is also required whenever
   its directory, lock, scheduler service or scheduling overlay exists. An
   unscheduled home installation without batch coordination needs only recovery
   locking; no unused dummy lock is created. Missing required or busy locks fail
   before configuration changes. Manual home snapshots remain single-operator
   operations and must not overlap deployment.
2. Resolve all installed Compose profiles, require Jena and its identity service,
   pull selected images and check Python Jena compatibility / tool CLI startup.
   The OCR image additionally imports its isolated CPU runtime without network.
3. Build image-only overrides and verify with real Compose that no other service
   fields change. Changed input files abort preflight. All expanded configuration
   (which contains secrets) stays in process memory and is never printed.
4. Save private rollback files, then atomically select small managed image
   overrides through `.env`. Existing base/overlay contents are retained.
5. Compare actual running image IDs. Replace only changed application consumers,
   with `--no-deps --wait`. API/identity are coupled and identity goes first.
   Verify API/backend readiness and unchanged namespace/Redis container IDs.

Tools and harvester services are never started by apply. Only future manual or
scheduled jobs use the new selections. No source import, migration, initialization,
service provisioning, timer change, signing-key rotation, media-VM deployment,
or infrastructure restart is part of this workflow. Preview compares configured
references; apply resolves actual image IDs, so pinning an already-running image
does not needlessly restart it. Repeating the same selection is a no-op.

Finish active interactive work before an application replacement. Existing locks
coordinate backups, harvesters and recovery; they do not block ordinary API users.
Container/CLI compatibility checks are not a substitute for home functional
acceptance, a live OCR recognition test, or release-specific data tests.

## Files and recovery

Managed files in `/opt/oldap/compose`:

- `routine-images.yml` for installed API/identity/frontends/tools.
- `routine-europeana-images.yml` and `routine-swisscovery-images.yml` for batches.
- `.env`: only `COMPOSE_FILE` and explicit provider Compose selectors change.

Partial releases preserve previously selected component images. Existing
selectors, secrets, policy/model mounts, application settings and schedules
remain authoritative. Existing home batch selectors are derived using the same
rules as the installed launcher, then made explicit. New managed files belong
to the deployed configuration and must be retained in its backups.

Each change has a private `routine-update-<timestamp>` directory containing
previous versions and a manifest identifying originally absent files and changed
consumers. Activation failure restores the written files and the previous
consumers. An unsuccessful rollback reports its directory and requires operator
inspection; do not blindly retry. A concurrent change is never overwritten during
rollback. A killed controller/process may require manual recovery from the same
manifest: hold all installed coordination locks, restore recorded files, remove only files
marked originally absent, then activate the recorded consumers in identity/API
order. Do not restore the database for an image-only rollback.

`oldap-jena-client-update.yml` is a compatibility wrapper around this implementation
for older explicit API/tools image arguments. `oldap-update.yml` is retained only
as the legacy GraphDB/Writer updater. The Make targets no longer call it or the
first-install `oldap-deploy.yml`. Initial provisioning and database/Jena runtime
upgrades remain separate reviewed operations.

## Property-history promotion (2026-11-11)

The [property-history deployment](property-history-production-20261111.md)
records the historical API selection and additive ontology updates on November 11.

## Full service releases

`plan-release-home` / `deploy-release-home` and `plan-release-vm` /
`deploy-release-vm` additionally support verified, backward-compatible Jena service
updates. Defaults select the host-specific images and the reviewed Jena 1.2.9
distribution with its complete hash manifest. Command-line paths can override
them. Production additionally holds the existing backup/harvester lock throughout
service maintenance. Both targets share the two-host drain/recovery implementation;
application images follow through the existing image-only boundary.
See [complete service release](home-service-release.md). Ordinary routine applies
refuse an active recovery maintenance marker; plan modes remain read-only.

## Mobile media on the production API

The optional [API overlay](../mobile-media-api-compose.yml) gives only
`oldap-api` the private `/opt/oldap/compose/mobile-media-api.env` file.
Keep it root-owned (0600) with one raw, unquoted value per line. Never
print the expanded Compose configuration. Include the file in private
configuration backups. Home and development use independent settings.

- `OLDAP_MOBILE_MEDIA_SERVICE_JWT_SECRET` must match the production media
  worker's dedicated key. Coordinate rotation on both hosts.
- `OLDAP_MOBILE_MEDIA_SERVICE_USER` is `mobilemedia`. The active OLDAP account
  has no project memberships, roles or administrator grants. The API checks
  the upload owner's permissions separately.
- `OLDAP_MOBILE_MEDIA_SERVICE_PASSWORD` is the dedicated production password.
  Never pass it to the media worker or the Jena identity callback.

Select the overlay in the core `COMPOSE_FILE` before `routine-images.yml`.
Keep batch selectors unchanged. For initial provisioning, hold the standard
maintenance and recovery locks, retain a private copy of the previous selection,
and compare resolved services in memory. Only the API's three settings may
change. The routine image workflow preserves the selected overlay. A credential
change alone requires API recreation even when the image digest stays the same.

Check the worker's regular lifecycle polls and API errors after activation.
An empty queue returns HTTP 204. A successful claim can lease real work, so
use a synthetic worker check only with a confirmed empty outbox. Test upload
writes and replay on disposable data. An image rollback preserves credentials.
To undo initial configuration separately, restore the previous selector under
the same locks after checking for intervening changes, then recreate the API.
Do not remove a service account while its credentials are in use.

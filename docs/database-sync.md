# Copy a production database to development

This workflow replaces the entire local or home RDF database with the last
successfully published production snapshot. It is not a merge. Ordinary fetch
only reads existing backup files: production stays online and unchanged.

## Scope and prerequisites

The prepared bundle includes TDB, Lucene and dataset-owned state. Users, roles,
password hashes and media references therefore come from production. Media
files, installed images, server credentials, URLs and service configuration are
not copied. A missing target media file is not repaired by a database reset.
Target Redis is initialized empty; its previous contents and the previous RDF
dataset are retained together for rollback. Log in again after resetting.

Finish pending uploads, imports and exports before applying. The operator must
prevent concurrent maintenance and new jobs. Home apply stops both API and media
consumers using the established maintenance sequence. It currently supports the
unscheduled home installation and refuses installed backup/harvest coordination
until that workflow is integrated. Production is never an allowed reset target.

Source and target Fuseki JAR hashes and the OLDAP storage format must match.
For versioned production releases, prepare reads the archived Compose selection,
checks the read-only Jena mount and verifies the selected build manifest against
its directory digest. Older releases retained in the same backup may differ.
Without a selected override, all archived runtime builds must agree.
This does not upgrade application images or prove compatibility of arbitrary
future application versions. Keep source and target application releases aligned.

## Download and prepare

Run from `oldap-setup`. Enable Uni VPN for production access. Use new directories
for each download and bundle; existing output directories are never overwritten.

```sh
make database-sync-fetch DATABASE_SYNC_SOURCE=fasnacht \
  DATABASE_SYNC_OUTPUT="$HOME/Library/Application Support/OLDAP/database-sync/download-YYYYMMDD"
make database-sync-prepare DATABASE_SYNC_SOURCE=fasnacht \
  DATABASE_SYNC_DOWNLOAD="$HOME/Library/Application Support/OLDAP/database-sync/download-YYYYMMDD" \
  DATABASE_SYNC_OUTPUT="$HOME/Library/Application Support/OLDAP/database-sync/bundle-YYYYMMDD"
```

Fetch checks the published immutable completion marker, archive size and SHA-256,
then rereads the marker. An interrupted download has no accepted manifest; retry
in a new directory. Prepare extracts only database members, rejects links,
traversal and duplicate members, and records an exact file inventory. The full
source archive can contain secrets; keep downloads and bundles private, outside
Git. Preparation does not copy those server secrets into the database bundle.

The Fasnacht source pins the Fuseki 6.3.0 JAR used by Jena service 1.2.9.
Preparation requires matching Fuseki hashes in **every** runtime build record.
An archive retaining an older incompatible release is rejected even when the
current release matches. Resolving the active source release from mixed
archives remains unsupported. Keep the original archive and checksums intact.

Local verification follows the installed `org.oldap.jena` LaunchAgent's
configured launcher under `local-jena`. An old `service-console` directory
does not identify the active distribution. The target paths and JAR hash
are checked again under the maintenance lock before switching.

## Local preview and reset

```sh
make database-sync-plan-local DATABASE_SYNC_BUNDLE="/absolute/path/to/bundle"
# Explicit replacement; briefly stops local development services:
make database-sync-local DATABASE_SYNC_BUNDLE="/absolute/path/to/bundle" \
  CONFIRM=local QUIESCED=yes
```

The plan shows snapshot time, source and target. Reset uses oldap-api's existing
`services-stop`/`services-start` workflow. The lower-level `apply` command leaves
services stopped. A failed reset/start requires inspection before reopening.

## Home preview and reset

Disable Uni VPN before accessing home.org. Use the protected become file:

```sh
make database-sync-plan-home DATABASE_SYNC_BUNDLE="/absolute/path/to/bundle" \
  ANSIBLE_BECOME_ARGS="-e @$HOME/.config/oldap/home-become.json"
make database-sync-home DATABASE_SYNC_BUNDLE="/absolute/path/to/bundle" QUIESCED=yes \
  ANSIBLE_BECOME_ARGS="-e @$HOME/.config/oldap/home-become.json"
```

Preview stages a private database bundle on the API VM and verifies it; it does
not stop services or modify the active database. Apply verifies it again, drains
writers, switches the dataset and Redis, and reopens only after backend readiness.
The old directories are not automatically deleted.

## Optional fresh production snapshot

This is deliberately separate and can cause a short production interruption.
Agree its timing before running it; ordinary fetch never invokes it.

```sh
python3 scripts/sync-database.py --source fasnacht fresh \
  --confirm-source fasnacht \
  --become-file "$HOME/.config/oldap/production-become.json"
```

Then fetch and prepare as above. Source definitions live in
`config/database-sync-sources.json`. A later independent HMB installation gets
its own verified source profile and inventory group; there is no cross-project
merge or project filtering.

## Rollback

The reset prints a private `database-reset-...` directory containing a receipt,
`previous-dataset` and `previous-redis`. Stop all target consumers again before
restoring this pair. For local development:

```sh
make -C ../oldap-api services-stop
python3 scripts/sync-database.py rollback --target local --confirm local \
  --quiesced --run "/absolute/path/to/database-reset-RUN"
make -C ../oldap-api services-start
```

Only restart after rollback succeeds. Changes made since reset are retained as
`post-reset-dataset` and `post-reset-redis`. Home rollback uses the same helper
as root on the API VM with `--target home --confirm home`, while both hosts are
quiescent and namespace recovery remains paused; reopen through the shared home
start sequence. There is no automatic home rollback playbook yet.

An exception during switching attempts to restore the previous directories.
A machine crash or interrupted process can leave a `prepared` receipt: inspect
the actual directory state before any restart. The helper deliberately refuses
to guess which rename completed. Retain rollback directories until acceptance.

## Acceptance, 2026-11-10

- 13 automated tests cover integrity, unsafe archives, interrupted downloads,
  explicit target boundaries, replacement failure and restoration of RDF/Redis.
- A separately prepared known home fixture opened in an isolated Java service;
  a query returned 23 named graphs. No live target was replaced.
- Home preview passed, creating only private staging files.
- Production snapshot `20261110T021504Z-60ca2638`, completed at
  `2026-11-10T02:19:36Z`, was fetched, checksum-verified, prepared and accepted by
  the local plan against its actual installed Fuseki JAR.
- A real local/home replacement and subsequent application acceptance remain
  the next explicit operator step. No fresh production backup was requested.

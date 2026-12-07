# KIMnet installation

`scripts/kimnet/install.py` installs an inactive, first-use configuration. Supply
an immutable standard harvester image, reviewed source/institution references,
the installed harvester TOML, the source-owned `oldap-harvesters/tools/run_kimnet.py`
plus its SHA-256, and the existing `scripts/run-locked.py`. Run `--help` for paths.
The reference JSON contains `external_source` and `media_agents` (exact approved
institution name to existing Agent IRI). Private references and credentials stay
outside Git. Only connection settings and permission grants are inherited from
the existing TOML; the excluded HDA Pratteln cannot enter the institution list.

The installer requires Python 3.11. An existing regular, nonsymlink shared
maintenance lock enables write readiness; otherwise it installs preview-only
readiness without creating or mounting the missing lock directory.
It refuses overwrites, stages files privately, and never starts containers,
imports or schedules. The installed `launch.py` appends its pinned overlay to
`OLDAP_EUROPEANA_COMPOSE_FILE`, preserving the installed backend, policy, secrets
and shared Redis writer gate. It rejects incomplete Jena settings. Validate both
TOML files offline with the accepted image before the first preview.

**Home:** the unscheduled full-service release workflow rejects
`/srv/storage/oldap-data/job-locks` even when no timer exists. Installation therefore
records `writes_ready=false` and omits that mount. Metadata previews do not connect
to OLDAP and need only the KIMnet overlap lock. Writes fail before container start
without the regular shared lock and its installed mount, and the container checks
again before executing the CLI. Enabling writes later requires reviewed lifecycle
coordination and overlay changes; do not create the directory merely to bypass
this boundary.
Home declines email and has no mail environment/sendmail. Use explicit `--no-mail`
there only after installation prerequisites are satisfied.

From the installed private directory:

```sh
python3 launch.py pilot --no-mail
python3 launch.py full --no-mail
```

The default is metadata preview. Both cohorts share a nonblocking KIMnet overlap
lock across the entire container run. When the existing shared lock is present,
the blocking maintenance wrapper is also held; it is mandatory for writes. Unique log/preview names prevent overwrites; report histories remain separate.
Explicit `--write-oldap` uses exactly the same coordination and requires separately
reviewed import authorization. No retry is performed. A nonzero status, invalid
summary or mail failure requires inspection before rerunning.

Production omits `--no-mail` and uses the existing reviewed
`/etc/oldap-harvest.env` via the service environment, with `HARVEST_MAIL_FROM`,
`HARVEST_MAIL_TO` and sendmail. Do not source credential files as shell scripts.
The copied source-owned runner submits SUCCESS/FAILURE mail; its notification-only
tests send actual messages and require authorization. No timer is supplied.
The production schedule is now Sunday 05:45 Europe/Zurich, moved after the
03:15 backup collision check. See [schedule and lifecycle checks](kimnet-schedule.md).
Missed runs are skipped, with no automatic retry; shared locking protects overruns.

## Updating an installed image

The private KIMnet overlay pins its own image, so a routine batch-image update
alone does not update KIMnet. Stop the KIMnet timer, finish existing jobs, and
validate the accepted replacement image before updating the standard/OCR batch
selectors through the [routine release workflow](routine-production-updates.md).
Then run `scripts/kimnet/update_image.py` as root on Production:

```sh
python3 scripts/kimnet/update_image.py --image "$KIMNET_IMAGE"
python3 scripts/kimnet/update_image.py --image "$KIMNET_IMAGE" --apply \
  --expected-overlay-sha256 "$REVIEWED_OVERLAY_SHA256" \
  --expected-installation-sha256 "$REVIEWED_INSTALLATION_SHA256"
```

Use the immutable image reference and original file hashes from the reviewed
plan. The updater requires existing KIMnet, shared maintenance and recovery locks;
it rejects active jobs/timers and recovery maintenance. It compares the entire
effective Compose configuration in memory, allowing only the harvester image to
change. Apply replaces the overlay and installation metadata under those locks,
retains private rollback files under `/opt/oldap/compose/kimnet-pin-update-*`, and
rolls back verification failures without overwriting concurrent edits. Expanded
configuration and credentials are never printed. These are separate update phases;
keep the timer stopped until both selections are verified. The updater neither
imports data nor restarts services or enables the timer. It is not applicable to
preview-only Home without the required shared coordination infrastructure.

The authoritative import/preview/reconciliation runbook is
`../oldap-harvesters/docs/kimnet-production.md`. Run isolated deployment tests with
`python3 -m unittest discover -s tests -p 'test_kimnet*.py' -v`.

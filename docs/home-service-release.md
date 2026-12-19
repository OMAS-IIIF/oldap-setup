# Complete home/production release: Jena service and application images

Use the two-phase release for compatible Jena and application image updates.
The workflow supports unscheduled Home and scheduled Production. For image
changes alone use the [routine workflow](routine-production-updates.md).

## Home

Run from the repository root. Review the plan before invoking deploy.

```sh
make plan-release-home
# Later, when the maintenance window is intended:
make deploy-release-home
```

The first command verifies the local artifact and reads the home selection and
application plan. It does not stage releases, pull images, change selections,
stop containers or initialize storage. Ansible uses its usual temporary script
transport. Both targets require existing SSH/sudo access to home; deployment
also uses the existing media.home.org maintenance path. The normal sudo prompt
or the existing protected `ANSIBLE_BECOME_ARGS` file can be used.

The Makefile uses `releases/current-home.json` for Home and `releases/current.json`
for Production. The corresponding manifests and directories under
`~/Library/Application Support/OLDAP/releases/` are listed below.

| Target | Manifest | Distribution |
| --- | --- | --- |
| Production | `releases/jena-service-1.2.16.json` | `20261219-production-jena/jena-service` |
| Home | `releases/jena-service-1.2.9.json` | `20261207-home-stack/jena-service` |

For another
release or checkout supply `RELEASE_FILE`, `JENA_SERVICE_MANIFEST` and
`JENA_SERVICE_RELEASE` on the command line. Use the same inputs for both steps.
The manifest checks every distribution file, including licenses and build
metadata. The service workflow performs no ontology import.

## Production

From the same `oldap-setup` directory, with the production VPN connected:

```sh
make plan-release-vm
# Later, when the production maintenance window is intended:
make deploy-release-vm
```

The target is
`oldap_prod` (`dhlab-oldap.dhlab.unibas.ch`), with the existing media peer
`dhlab-iii.dhlab.unibas.ch` and service root
`/srv/storage/oldap-jena-production-20261108`.

Production embeds literal bind paths in its consolidated Compose configuration.
The updater writes an immutable `service-release-<hash>.json` containing only the
service mount override, and selects it through `.env`. The original Compose file
is untouched; existing core and batch selectors are preserved. Rollback restores
the exact previous `.env`; unselected service overrides stay available for recovery.
Actual Compose resolution must still show only the service mount source changing.

Before any service drain, production requires the existing maintenance lock and
holds it in a unique systemd service using the same reviewed lock-holder script
as backups. Exclusive readiness is required before pausing recovery or stopping
writers. Busy locks abort without draining. The holder survives SSH interruption.
It is released only after verified service activation or successful rollback and
reopening; incomplete drain/recovery retains it for operator recovery. The unit
name and receipt path are printed before maintenance. Do not stop the holder until
the stack is known recovered. Timers are not changed; their jobs use this lock.

The service lock is released before the separate application phase, whose existing
updater obtains the same locks itself. If a scheduled job wins that gap, the image
update refuses rather than running concurrently; repeat after that job finishes.

## Service phase

1. Verify the local artifact and selected/running service mount. Refuse a
   partially installed or unexpectedly changed release. A repeat of the same
   running artifact skips the entire service maintenance phase.
2. Require the known healthy two-host layout, stage a new immutable service
   directory, and verify its complete hash inventory remotely.
3. Claim recovery maintenance without taking over an existing operation. Routine
   image updates now reject the maintenance marker under the same recovery lock.
4. Use the existing home drain: close media ingress, finish media writers, close
   API ingress, stop namespace consumers, and cleanly stop Jena/Redis. Compaction
   is allowed to finish; Jena is never killed to meet an update deadline.
5. Save private `before.env`/`after.env` under
   `/opt/oldap/compose/service-update-*/selection`. Resolve the candidate with real
   Compose and require **only the release bind-mount source** to change (or select the equivalent mount-only override for production). Existing
   dataset, receipts, indexes, configuration, credentials, memory settings and
   Java runtime image are preserved. No `--init`, reset or data migration occurs.
6. Recreate Jena, then identity/API and any existing console in its namespace.
   Verify backend/API readiness and the actual running release mount before
   reopening ingress and resuming recovery.

The implementation reuses the existing drain/start tasks. Ingress reopening is
shared in `tasks/jena-home-reopen.yml`; the default backup/recovery behavior is
unchanged, while service updates can keep ingress closed during verification.
Only one operator should run unscheduled-home maintenance, as with the existing
home backup workflow. Finish active interactive work before deployment.

## Failure handling and rollback

An activation failure after a clean drain stops any newly started consumers and
the owner, restores the exact previous environment, recreates the previous
service and verifies it before reopening. A concurrent `.env` edit is never
overwritten. Old release directories and the receipt are retained.

If draining is incomplete, shutdown is unclean, rollback fails, or reopening
fails, the play fails and leaves maintenance for operator inspection. It does
not pretend that an interrupted operation completed. Inspect both hosts and the
private receipt before continuing; do not simply remove the recovery marker or
copy an old environment over later application selections.

This is a **two-phase release**, not one transaction across hosts and images.
Only after successful service activation/reopening does the existing image-only
updater run. Its own rollback restores application selections on failure; the
activated Jena service remains in place. Repeating the same command skips
the completed service phase and retries the applications. Only use this order
when the new service works with the previous application images. Storage and
configuration migrations require separate review and backups.

## Implementation and local acceptance

- `oldap-jena-release.yml`: shared orchestration and explicit target/phase boundaries.
- `oldap-jena-release-home.yml`: compatibility wrapper restricted to home.
- `tasks/jena-service-production-lock.yml`: existing backup/harvester lock integration.
- `scripts/update-jena-service.py`: complete artifact checks, read-only plan,
  maintenance claim, mount-only selection and guarded rollback.
- The selected service manifest records the complete artifact hashes.
- `tests/test_jena_service_update.py`: file tampering, symlink/extra-file rejection,
  no-op/drift checks, real Compose resolution, rollback and concurrent edits,
  stopped-consumer enforcement, Make dispatch and local Ansible failure paths.
- Existing routine-update, console and home backup/recovery tests cover the
  shared behavior. The backup test fixture now supplies its required home host
  variable for the existing production-only completion condition.

All tests use local fixtures; no home/production connection or deployment is part
of acceptance. Use `plan-release-home` or `plan-release-vm` to check the installed layout before deployment.

## Delegated media access

`inventory.ini` declares both media peers separately, outside the API `oldap`
group. Home media explicitly uses `/usr/bin/sudo.ws` and `/usr/bin/python3`;
production media pins Python while retaining its normal sudo implementation.
Delegated connections do not inherit these host-specific API settings. Missing
media settings previously caused a sudo prompt timeout at writer inventory,
before staging, maintenance locking or service interruption.

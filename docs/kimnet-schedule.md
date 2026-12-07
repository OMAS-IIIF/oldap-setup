# Production KIMnet schedule

Activated on 2026-12-07 after explicit import/scheduling authorization. The user
moved the original Sunday 03:15 slot to **Sunday 05:45 Europe/Zurich** after the
collision check. `oldap-kimnet.timer` invokes `oldap-kimnet.service`; the service
runs the installed full-cohort launcher with `--write-oldap` and the existing
mail environment. Its next initial trigger is 2026-12-13 05:45 CET.

## Collision and lifecycle checks

| Existing activity | Observed production timing |
| --- | --- |
| Jena compaction admission | 01:00–03:00 Europe/Zurich; admitted work may finish later. |
| Coordinated backup | Every day 03:15; recent completion 03:19–03:23. |
| Europeana/Swisscovery | Sunday 05:00; November/December observed exits by 05:15:18, including failed runs. |
| System maintenance | Sunday filesystem scrub around 03:10; system weekly cron 06:47. No separate OLDAP cron entries or root/rosenth crontabs. |

The new 05:45 trigger leaves about 30 minutes beyond the latest observed weekly
exit. This is not a duration guarantee: the existing shared maintenance lock
serializes backup and harvesting even if an earlier job overruns. The KIMnet
source lock prevents simultaneous pilot/full runs. Existing backup and harvest
timer hashes were verified unchanged.

`Persistent=false` deliberately skips missed invocations instead of introducing
an unconfirmed catch-up policy. There are no automatic retries or runtime/stop
kill deadlines. Inspect partial-import and mail outcomes before an explicit
replay. Disable the timer to prevent future runs; let an active import finish.
Mail reporting uses the source-owned runner and existing recipients.

## Installation and verification

Apply `oldap-kimnet-schedule.yml` with the existing protected production become
variables. The playbook checks installed prerequisites, verifies systemd syntax,
and enables **only the timer**; it never starts the import service directly.
A manually authorized full run uses:

```sh
systemctl start --no-block oldap-kimnet.service
systemctl show oldap-kimnet.service -p ActiveState -p Result -p ExecMainStatus
```

Ansible syntax validation and installed `systemd-analyze verify` passed. Calendar
checks on the production host retain 05:45 local time at both 2027 transitions:
2027-03-28 05:45 CEST (03:45 UTC), 2027-10-31 05:45 CET (04:45 UTC).
Initial activation verified enabled/active timer and inactive, never-started
service. Receipts and hashes are retained in the local release bundle
`20261207-kimnet-activation/schedule-receipt.json`. Import results are recorded
separately by the harvester; timer activation is not an import receipt.

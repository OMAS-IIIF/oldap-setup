# Production holdings deployment, 2026-12-18

[Release pins](../releases/production-holdings-20261218.json) and
[verification receipt](production-holdings-20261218-results.json).

The existing tools 1.2.8 image installed three optional ArchiveObject properties.
Only the frontend container restarted. The scheduled standard and OCR selectors
and private KIMnet overlay use 0.1.25. Native OCR reproduced the prior 171-byte
result. No harvest ran. KIMnet resumed its nonpersistent Sunday 05:45 Zurich timer.

The one-time locked update used retained creation snapshots from four runs.
It added collection and inventory to 1,088 parents, and subcollection to 478.
A durable journal and original plan are stored under
`/opt/oldap/compose/kimnet-holdings-20261218`. Keep these private. The anonymous
API matched all reviewed fields and the replay found no further changes.
The browser returned identical key sets across all pages. Desktop Chromium
and narrow WebKit confirmed 330 hits for Nachlass Theodor Strübin and successful
filter removal. A story caption opened its linked archive record.

## Rollback

Check for intervening changes. Hold the inactive-job KIMnet timer and use
the [previous pins](../releases/production-holdings-20261218-rollback.json)
with the [routine plan/apply workflow](routine-production-updates.md).
Restore the private KIMnet overlay with the previous standard image via
the [guarded updater](kimnet.md#updating-an-installed-image). Check both
plans, restore the timer and verify public health. Keep the additive fields
and data in place. Reversing data separately requires a new per-object
review against the journal and subsequent edits. Never replay the original
write job or replace the current model with the old backup.

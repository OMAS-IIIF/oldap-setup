# Production KIMnet priority, 2026-12-14

[Release selection](../releases/production-kimnet-priority-20261214.json) and
[verification receipt](production-kimnet-priority-20261214-results.json).

FasnachtsPage 0.1.66 gives verified direct KIMnet images priority within the
current public search. The browser traversed all result pages before and after
the update. Standard results went from 1,451 to 1,397 and unfiltered results
from 1,825 to 1,771. In each case the difference was exactly the 54 reviewed
Europeana media keys, with all corresponding KIMnet parents retained.
The Europeana-only filter returned the same 286 keys. Image requests were
blocked during traversal. No records, grants or links were modified.

The routine standard and OCR selectors and the private KIMnet overlay use
harvester 0.1.24. Both OCR versions produced identical text on the native
AMD64 host using the same read-only model and test page. No harvest ran.
The failed December 13 unit state remains until a subsequent run. The next
scheduled harvest is December 20 at 05:00 Europe/Zurich, followed by KIMnet at
05:45. All captured schedules match their previous state. Only the frontend
container was replaced. API 1.2.14 and Jena health passed.

## Rollback

Hold the nonpersistent KIMnet timer and use the
[previous selection](../releases/production-kimnet-priority-20261214-rollback.json)
with the [routine Production plan/apply process](routine-production-updates.md).
Restore the private KIMnet pin using the same previous standard digest and
the [guarded image updater](kimnet.md#updating-an-installed-image).
Verify both selections, restore the timer and recheck public health and schedules.
Private backup paths are recorded in the receipt.

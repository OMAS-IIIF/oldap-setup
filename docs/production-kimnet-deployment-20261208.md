# Production KIMnet deployment — 2026-12-08

Deployed accepted API/identity 1.2.11 with oldaplib 1.2.11, FasnachtsPage 0.1.62,
and standard/OCR harvesters 0.1.21. Tools 1.2.7 is available on demand; no tools
service was provisioned. Java Jena 1.2.9 and Redis retained their container IDs.
The private KIMnet image pin and exact accepted host notification runner were
updated under existing overlap, maintenance and recovery locks.

The sole model mutation lowered ArchiveObject/dcterms:type minCount from one to
zero. A validated pre-change ZIP, complete before/after model snapshots and a
zero-operation replay confirm that maxCount one, taxonomy and other model
semantics remain unchanged. Restoring minimum one after unclassified objects
are created or updated requires data reconciliation; image rollback alone does
not restore this constraint.

Final image plans were unchanged, API health returned 200, Jena was ready, and
neither the mutation gate nor recovery barrier was present. The KIMnet timer
was previously active/enabled and was stopped for deployment without changing
its unit files. It remained inactive/enabled at handoff. This deployment stage
did not harvest, reconcile metadata or resume the timer; those are separately
owned follow-on operations.

The [deployment receipt](production-kimnet-deployment-20261208.json) contains
immutable image references, verification, model backup hash and the three
private rollback locations. The installed operator evidence is retained under
`/opt/oldap/compose/kimnet-release-20261208-021`.

## Final acceptance

The authorized metadata reconciliation is complete: 971 parents, including 195
structured datings, and 1,144 image descriptions, with no conflicts. Complete
public API readback, zero-change replan and nine browser views passed. See the
[sibling reconciliation receipt](../../oldap-harvesters/docs/kimnet-production-reconciliation-20261208.json).
The timer is again active/enabled, with unchanged Sunday 05:45 Europe/Zurich
scheduling; next trigger is 2026-12-13 05:45 CET. No service/import was started by
restoration. API health and released mutation/recovery gates are verified.

Use `releases/production-kimnet-20261208.json` for repeat image plans. Existing
unrelated changes to `releases/current.json` were not included in this deployment.

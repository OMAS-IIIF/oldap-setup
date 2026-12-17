# Property history — production deployment, 2026-11-11

The owner authorized production activation after the successful home deployment
and enabled VPN access. The exact home image was promoted without rebuilding,
relabeling or publishing another package. Jena/Fuseki is the sole target backend.

## Active artifact and scope

- Library/API: `1.0.1+jena.rc1.f4621e4dee0b`.
- Immutable multiarch image:
  `lrosenth/oldap-api@sha256:9064a52835c3cdf4f4963a58c71c32b81ab960c2a87902a726cc2b5e08e8c5a0`.
- Production selection: `releases/production-property-history-20261111.json`.
  The API entry in `releases/current.json` now selects this digest too, preventing
  later routine deployments from reverting the feature. Other selections remain
  unchanged; the artifact retains its candidacy version rather than claiming a
  new stable package release.
- Only `oldap-api` and `oldap-jena-identity` were replaced; all six other running
  container IDs remained unchanged. Backend, Redis and frontends were retained.
- Tools/harvester image pins retain their previous library versions. This rollout
  enables automatic history for the deployed API writes; older direct-library
  tools require a separate update.

## OLDAP ontology

The private native Fuseki endpoint received the same 21 additive triples used on
home, covering `PropertyHistory` and its six properties. The ontology grew from
45 to 66 triples. Existing definitions and all application data were retained.
No SHACL shapes, data migration or fulltext rebuild were introduced.

Preparation and insertion acquired the installed batch-maintenance lock and
namespace-recovery lock, in that order. Existing incompatible definitions would
have stopped the operation instead of being overwritten. The deployment helper
saved the original ontology and exact added triples before sending the update.

## Completion checks

- The normal shared updater completed successfully, including container/backend
  readiness and unchanged infrastructure identity checks.
- Installed history/API-view source hashes match the retained home build bundle.
- `https://api.oldap.org/health` reports `status=ok`, Jena `reachable`, and version
  `v1.0.1+jena.rc1.f4621e4dee0b`.
- `https://fasnacht.digital/landingpage` returns HTTP 200.
- Native readback confirms the seven history definitions. No additional feature
  validation campaign, SHACL validation or production business-data write test was
  performed, in accordance with the owner's requested scope.

## Recovery and retained evidence

Private local production bundle:
`~/Library/Application Support/OLDAP/releases/20261111-property-history-production/`.
It contains the production-specific ontology playbook/helper, additive patch,
container snapshots, deployment logs/checks and `rollback-images.json`.
The exact image sources/wheels and publication evidence remain in the sibling
`20261111-property-history-home/` bundle.

Private production ontology backup:
`/srv/storage/oldap-releases/20261111-property-history/oldap-onto-before.ttl`.
Its SHA-256 is
`04085b2d4fdeec26e37c1c7a498fd0aaa1b98bd45142802082681ebbec595584`.
The same directory contains `ontology-added.nt` and `ontology-rollback.ru`.
Use the private native endpoint under both coordination locks for any ontology
rollback; remove only the added triples rather than replacing entire graphs.

Compose recovery directory:
`/opt/oldap/compose/routine-update-20261111T150600672366Z`.
Previous API/identity digest:
`lrosenth/oldap-api@sha256:7fed616c31b8c298d02778e807bb0713746f0f21cb722662548796d9a573070a`.
Use the shared `make deploy-vm` workflow with the retained rollback selection if
needed. Keep existing history records even if application images are reverted.
An image rollback does not require restoring application data.

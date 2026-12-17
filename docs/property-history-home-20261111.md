# Property history — home deployment, 2026-11-11

The owner authorized deployment to home.org, including the OLDAP ontology update.
Jena/Fuseki is the only target backend. No additional SHACL shapes or feature
validation campaign was requested. Production and frontend changes are outside
this deployment.

## Artifact and ontology

- Library/API candidate: `1.0.1+jena.rc1.f4621e4dee0b`.
- Source fingerprint: `f4621e4dee0b2fa19bede5c5ae2b863d3976eb35a9ee8af442b0473a8099e710`.
- API AMD64 image ID: `426f148ead62c421753f2ee6bc9e60b8b5ff4174621311c2f53f807230c8b441`.
- API ARM64 image ID: `5b6072488407c7bda7e51c79100cc2cb58441b458200c52450cd51ae37336c20`.
- Reused the accepted API 1.0.1 third-party constraints; no package-index release
  or stable/latest tag replacement.
- Added 21 triples to `http://oldap.org/base#onto` through the private native
  Fuseki administration endpoint under the installed recovery lock. The seven
  subjects are `PropertyHistory`, `historyResource`, `historyProperty`,
  `historyUser`, `historyTimestamp`, `historyValue`, `historyDatingSnapshot`.
- Existing ontology triples were retained. The pre-update ontology had 45 triples;
  its saved Turtle SHA-256 is
  `cb9e4e62cd6a2e179bb2be270936b1186a68f45cf852d4e1cd5c4d93a3da0564`.
- No data-graph rewrite, SHACL update, backend restart or fulltext rebuild.

## Recovery and evidence

Private local bundle:
`~/Library/Application Support/OLDAP/releases/20261111-property-history-home/`.
It retains exact sources/wheels, image build/acceptance logs, ontology patch and
playbook, before-container identities and an image rollback selection.

Private home ontology evidence:
`/srv/storage/oldap-releases/20261111-property-history/`.
`oldap-onto-before.ttl` preserves the original graph; `ontology-rollback.ru`
removes only newly introduced triples. Use the same private native endpoint and
recovery coordination for rollback. Do not clear/replace the complete ontology
or data graphs. Existing history data is retained even if API images are reverted.

Previous API/identity selection:
`lrosenth/oldap-api@sha256:7fed616c31b8c298d02778e807bb0713746f0f21cb722662548796d9a573070a`.
Use the bundle's `rollback-images.json` with the shared `make deploy-home`
workflow if required. Its normal configuration backup covers image selection.

## Deployment result

Deployment completed successfully through the shared image-only updater.

- Published immutable API multiarch reference:
  `lrosenth/oldap-api@sha256:9064a52835c3cdf4f4963a58c71c32b81ab960c2a87902a726cc2b5e08e8c5a0`.
- Home-only selection: `releases/home-property-history-20261111.json`.
  The later production promotion on the same day also updated the API entry in
  `releases/current.json`; routine deployments now retain this history image.
  See `property-history-production-20261111.md`.
- Only `oldap-api` and `oldap-jena-identity` were recreated. All six other running
  container IDs remained unchanged, including Jena, Redis and frontends.
- Compose recovery snapshot:
  `/opt/oldap/compose/routine-update-20261111T135532357829Z`.
- Installed library/API versions and the history/API-view source hashes match
  the retained release bundle. Public `/health` reports `status=ok`, Jena
  `reachable`, and `v1.0.1+jena.rc1.f4621e4dee0b`. Fasnacht landing page returns 200.
- Both container architectures completed the existing publication gate on
  isolated Docker datasets. No additional feature tests, SHACL verification or
  business-data writes were performed against home.
- Production, frontend code, tools/harvester image pins and the VPN configuration
  were not changed. Older direct-library tools retain their prior library until
  separately updated; automatic history here applies to the deployed API writes.

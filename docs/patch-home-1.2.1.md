# Home patch deployment 1.2.1

Deployed the published 1.2.1 API/identity images and on-demand tools selection on
2026-11-15 using the shared image-only updater. Running API/library and installed
tools/library report 1.2.1. This includes the generated taxonomy shape exclusion
from editable resource parsing in mixed taxonomy/reifier models.

Only API and identity containers changed. Jena 1.1.0, Redis, Caddy and all three
frontends retained their container IDs. No ontology migration was required.
Production and the media VM were not changed. No import or business-data write
was performed.

Health/status, Fasnacht and app HTTPS checks pass with system CA verification.
Anonymous-token authentication and a public MediaObject search pass. The model
endpoint rejects unauthenticated access. The final plan has no pending changes.
Published-image regression and packaged Jena coverage is recorded in
`../../oldaplib/docs/release-1.2.1.md`; deployment evidence and exact digests are in
[the home receipt](patch-home-1.2.1-results.json).

## Subsequent updates and rollback

Use the home-specific selection; the production default remains independent:

```sh
make deploy-home RELEASE_FILE=/Users/rosenth/ProgDev/OLDAP/oldap-setup/releases/home-1.2.1.json
```

Private rollback configuration: `/opt/oldap/compose/routine-update-20261114T231736631877Z`.
Previous image selection: `releases/home-1.2.0.json`. Follow the coordination and
recovery procedure in `routine-production-updates.md`; an application rollback
does not restore or remove database contents.

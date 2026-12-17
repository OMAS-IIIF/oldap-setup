# Home API patch deployment 1.2.2

Home now runs API/identity 1.2.2 with unchanged oldaplib 1.2.1. The patch corrects
Jena archive placement summaries and replaces repeated per-medium placement scans
with a set-based join. Docker images for AMD64 and ARM64 passed installed and
real-Jena checks before publication. Source/tag and receipts are pushed in oldap-api.

Deploy/reapply with the home-specific selection:

```sh
make deploy-home RELEASE_FILE=/Users/rosenth/ProgDev/OLDAP/oldap-setup/releases/home-1.2.2.json
```

Only API and identity containers changed; Jena, Redis, Caddy and all three
frontends retained their IDs. No migration or business-data write occurred.
Health and public archive HTTPS pass. Public and configured-account acceptance
each verify 20 direct media and three entries against ordinary linked-media
search counts. The 255-medium entry takes 0.145/0.157 seconds, measured inside
the deployed API container. These are single samples. Final plan has no changes.

Rollback through the same updater using `releases/home-1.2.1.json`. Private
configuration backup: `/opt/oldap/compose/routine-update-20261115T223704559931Z`.
Production and on-demand tools retain their existing selection.

See [receipt](patch-home-1.2.2-results.json) and
[API release notes](../../oldap-api/doc/release-1.2.2.md).

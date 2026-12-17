# Production coordinated patch deployment

Production now runs the home-accepted API/identity 1.2.3 with oldaplib 1.2.2.
Only API/identity containers changed. Tools 1.2.2 is in the explicit release
selection but is not installed on production; no tools service was provisioned.
Harvester runtime, frontends, Jena and Redis remain unchanged. No business-data
writes, migrations or harvesting jobs were performed.

API health and archive HTTPS pass. Public and authenticated read checks each
verify 20 media and three linked entries, including the 255-medium entry.
Title search finds 21 records for Laterne; extracted-text search finds 48 for
Fasnacht. Result samples and counts agree. Final plan has no configuration changes.

Reapply with `make deploy-vm RELEASE_FILE="$PWD/releases/production-1.2.3.json"`.
Rollback uses the same target with `releases/production-1.2.3-rollback.json`.
Private configuration backup: `/opt/oldap/compose/routine-update-20261119T223351103332Z`.
Use the established protected become-vars file or interactive sudo prompt.

Python consumers must handle set-valued subPropertyOf; API singleton values retain
the string wire format. This deployment introduces no frontend editor for multiple
parents. See [receipt](patch-production-1.2.3-results.json) for exact images and checks.

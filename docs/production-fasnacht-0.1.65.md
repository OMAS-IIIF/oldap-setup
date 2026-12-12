# Production archive draft patch, 2026-12-13

FasnachtsPage 0.1.65 creates private archive drafts with explicit editor grants. Production uses the [verified release digest](../releases/production-fasnacht-0.1.65.json) from frontend commit `0c862d51`. Both platform images passed startup checks. The scheduled backup completed before the deployment. Only the frontend container was replaced. The final routine plan found no further change. API/Jena health, archive and admin endpoints passed, and all other running containers and timer states matched the baseline. See the [verification receipt](production-fasnacht-0.1.65-results.json).

To restore 0.1.64, use the [rollback selection](../releases/production-fasnacht-0.1.65-rollback.json) with the [routine Production plan/apply workflow](routine-production-updates.md). The private updater backup is `/opt/oldap/compose/routine-update-20261212T230445568389Z`.

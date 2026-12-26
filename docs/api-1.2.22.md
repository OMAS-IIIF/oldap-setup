# API 1.2.22 deployment, 2026-12-26

[The API selection](../releases/api-1.2.22.json) pins Docker Hub
`lrosenth/oldap-api:v1.2.22` for Home and Production. API commit
`344196e` uses oldaplib 1.2.17 at `24893bf` with the previous third-party
constraints. The [image workflow](image-build-workflow.md) verified AMD64
and ARM64 with disposable Jena. Each image also passed 102 tests and 144
subtests. The latest tag was unchanged.

Only oldap-jena-identity and oldap-api restarted. Both hosts reported
v1.2.22 and reachable Jena over HTTPS. Both containers on each host matched
the selected digest and passed decimal range checks in memory. Full plans
confirmed all selections and Jena distributions unchanged after applying
the API pin. No TGB data or model changes were required.

| Host | Jena | Previous API selection | Backup under /opt/oldap/compose |
| --- | --- | --- | --- |
| Home | 1.2.9 | [Home rollback](../releases/home-serverurl-20261224.json) | routine-update-20261226T215328522219Z |
| Production | 1.2.16 | [Production rollback](../releases/production-serverurl-20261224.json) | routine-update-20261226T215424226744Z |

For rollback, use the absolute path of the previous selection as
`RELEASE_FILE` in the [routine plan and apply workflow](routine-production-updates.md).
Verify the full plan before and after. Rollback restores the decimal
validation defect. Controller receipts are under
`~/Library/Application Support/OLDAP/releases/20261226-api-1.2.22/`.

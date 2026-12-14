# Production page statistics

Scope: API/identity 1.2.16 and FasnachtsPage 0.1.69. The frontend adds source attribution in the country panel and CSV compared with the Home-tested 0.1.68. [Production policy](../config/page-statistics/production.json) covers fasnacht.digital and fasnacht.oldap.org as a single site. See the [installation and rollback procedure](page-statistics-20261215.md).

## Country lookup and maintenance

The local, unmodified [DB-IP Country Lite](https://db-ip.com/db/download/ip-to-country-lite) database is distributed by [DB-IP](https://db-ip.com/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). December 2026 [MMDB download](https://download.db-ip.com/free/dbip-country-lite-2026-12.mmdb.gz). The published SHA-1 applies to the uncompressed file. Local SHA-256 of Country.mmdb is `83d74f5ddede7aa8a842e4025318f5428e06db969593a9210b92c80b17c09c1d`. The file stays outside Git and images. No visitor addresses go to DB-IP.

- Production Caddy is the direct peer on compose_default. Only 172.18.0.7/32 is trusted. Recheck the exact address and the rightmost forwarded hop after any Caddy or network replacement. If the peer changes, review the site policy before restarting the API. Never trust the entire Docker network by default.
- Review monthly releases manually. Verify the uncompressed checksum against the provider, test known IPv4 and IPv6 ranges with the installed reader and retain the previous copy. With installed maintenance locks held and writers idle, atomically replace /opt/oldap/compose/page-statistics/Country.mmdb (root:101, mode 0640). Restart only the API to reopen the file. Check health and a real country result, then record the new hash. No update scheduler or new external service is required.
- Country is approximate. VPNs, relays and mobile networks can change the reported country. Missing data remains unknown. Removing country_database and trusted_proxies from the installed policy and restarting the API disables lookup without deleting historical totals.

## Acceptance and rollback

[Production image pins](../releases/production-statistics-20261215.json) match both registry platforms and the final no-change plan. Only the API, identity callback and frontend images changed. Jena, Redis, Caddy and SALSAH retained their IDs. API health reports Jena reachable. No schedules changed.

Both architectures passed isolated GeoIP checks. The frontend passed enabled and disabled container checks, and the local browser verified attribution in the CSV. A production navigation through the VPN counted once as unknown. An external HTTP page and count check from Home counted once as CH. Both intentional landing counts remain in the report. Anonymous report requests returned 401. Authenticated report rendering was tested locally with fixtures.

For rollback, follow the [overlay rollback procedure](page-statistics-20261215.md) with the private selector backup in /opt/oldap/compose/statistics-backup-fygaurkt and [previous pins](../releases/production-statistics-20261215-rollback.json). The routine image backup is /opt/oldap/compose/routine-update-20261214T233719921705Z. Check for subsequent changes first. Keep the statistics directory intact.

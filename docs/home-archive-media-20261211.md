# Home grouped archive release, 2026-12-11

FasnachtsPage 0.1.64 and API/library 1.2.14 are active on Home. The partial digest selection also pins the on-demand tools 1.2.8 and standard/OCR harvesters 0.1.22. Only the API, identity and frontend containers were replaced. The subsequent plan confirmed every selected digest. Jena, Redis, proxy, sibling applications and batch-unit states matched the pre-release snapshot. External HTTPS health reported Jena reachable. The cataloguing route accepted an OPTIONS request and advertised POST.

Anonymous browser checks covered all 376 default results across eight pages and all 728 unfiltered results across 16 pages. Both result sets matched independent OLDAP reads. Page navigation reused the existing search. The Golden Book appeared once with 255 digital assets. A search for Mackiswil opened page 204. Tests also covered grouped exact hits, an individual Europeana medium, return navigation and an empty result. The previous and candidate OCR images produced byte-identical output on native Home AMD64.

## Rollback

Use the verified previous selectors with the normal guarded Home workflow from this repository:

```sh
make plan-home RELEASE_FILE="$PWD/releases/home-archive-media-20261211-rollback.json"
make deploy-home RELEASE_FILE="$PWD/releases/home-archive-media-20261211-rollback.json"
```

The private updater backup is `/opt/oldap/compose/routine-update-20261210T232138359046Z`. The Home Docker/root filesystem had 1.4 GiB free after activation (98% used). Dataset storage is on a separate volume. See the [image selections](../releases/home-archive-media-20261211.json) and [verification receipt](home-archive-media-20261211-results.json).

# KIMnet metadata release on Home — 2026-12-07

Home now selects API/library 1.2.11, tools 1.2.7, harvester 0.1.21 (standard and OCR)
and frontend 0.1.62. The approved release is `releases/home-kimnet-20261207.json`;
`releases/current.json` and Production selections were not modified by this work.

All source releases/tags are pushed. Library and tools wheels/sdists are on PyPI;
images use tested immutable digests. Frontend source excludes the unrelated local
FieldInfo/Floating-UI changes. Exact component acceptance is recorded in sibling
release receipts. Routine Home update tests: 20 passed; private pin/runner update
recovery tests: 10 passed, including SIGKILL between replacements.

The image-only Home workflow backed up its selectors and replaced API/identity
and the frontend; Java 1.2.9 and Redis containers were preserved. The separately
pinned KIMnet image and host mail runner were then updated under existing overlap
and recovery locks. A durable pending marker and verified three-file backup
support explicit recovery; the private operator helper provides --rollback-only.
No timer, import, new shared lock or email was started. writes_ready remains false.

Only ArchiveObject/dcterms:type minCount changed 1→0 through the normal API tools
loader. The complete before-state ZIP remains in the private operator directory.
Semantic before/after comparison preserved maxCount 1, taxonomy and all other model
values; a second plan contains zero operations. Existing resources were not edited.

API health, installed versions and public anonymous frontend checks passed. The
final deployment plan reports no configuration changes. Home acceptance precedes
any future Production promotion. The user should review the public archive detail
presentation; metadata imports and cleanup remain separate explicit operations.

## Evidence and rollback

See [credential-free receipt](home-kimnet-20261207-results.json) for digests,
selector/runner backup paths and checks. Private host evidence is under
/opt/oldap/compose/kimnet-release-20261207-021. Restore exact recorded image selectors
through the existing deployment workflow; pin/runner recovery uses the guarded
private helper. Reinstating minCount 1 requires first checking for records without
classification. Do not restore the complete ontology or reset the database.

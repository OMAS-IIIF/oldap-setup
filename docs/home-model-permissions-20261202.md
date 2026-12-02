# Home model permission release — 2026-12-02

Home runs oldap-api 1.2.9 and selects oldap-tools 1.2.5 for on-demand CLI jobs.
Both images contain oldaplib 1.2.8. The Home deployment restarted the API and
identity service. All six other running container IDs were preserved. The public
health endpoint reported API 1.2.9 and a reachable Jena backend. The final
deployment plan matched both configured digests.

The released CLI ran against the Home API using a temporary account with
ADMIN_MODEL on one UUID-identified test project and only ADMIN_LISTS on another.
A dry run planned one class, the import wrote its backup ZIP and created Actor,
and a second dry run planned zero changes. Reading the model returned Actor.
The same account's class PUT in the other project returned HTTP 403 and a fresh
model read confirmed the class was absent. The account, both models and both
projects were deleted and their absence verified via HTTP 404.

[Home selection](../releases/home-model-permissions-20261202.json) and
[previous Home image digests](../releases/home-model-permissions-20261202-rollback.json).
For image rollback use the previous selection with the standard Home plan/apply.
Private Compose backup: `/opt/oldap/compose/routine-update-20261202T162333230705Z`.

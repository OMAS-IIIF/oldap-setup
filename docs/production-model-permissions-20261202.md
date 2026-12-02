# Production model permissions — 2026-12-02

Applied the [Home-tested image selection](../releases/home-model-permissions-20261202.json).
Production reports API 1.2.9, oldaplib 1.2.8 and a reachable Jena backend.
Only API and identity containers restarted. The final production plan reports no
pending changes. Production uses the CLI on demand. Its Home-tested image
passed the CLI version, ontology load help and library version checks on the host.

A read-only project check confirmed that the import account is active and has
ADMIN_MODEL and ADMIN_LISTS on the target project IRI. The project contains
nine lists and no resource classes. The real class write, readback, cross-project
denial and idempotent dry run were verified on Home. The production import
remains under the project owner's control.

[Rollback selection](../releases/production-model-permissions-20261202-rollback.json)
for the production routine plan/apply workflow. Private Compose backup:
`/opt/oldap/compose/routine-update-20261202T162734327032Z`.

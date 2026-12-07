# Repository instructions

- Use the documented plan/apply workflows for installed Jena deployments. Pin release images by registry digest and verify the complete service distribution manifest; see `docs/home-service-release.md` and `docs/routine-production-updates.md`.
- Preserve existing maintenance, recovery and batch locks. Drain writers and stop Jena cleanly; never initialize or reset an installed database during an update.
- Keep credentials and expanded Compose configurations out of logs and Git. Use existing protected credential files.
- Image deployment or launcher installation must not implicitly start imports or enable schedules.
- This workspace can contain unrelated pending deployment changes. Stage only task-owned files or hunks, and preserve existing local changes.

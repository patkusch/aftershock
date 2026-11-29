# Releasing

1. Change the version in `pyproject.toml`, `aftershock/__init__.py` and `CITATION.cff`. A test fails if they differ.
2. Move the "Unreleased" notes in `CHANGELOG.md` under the new version and date.
3. Commit as "Release X.Y.Z", push, and wait for CI to pass.
4. Tag that commit as a GitHub release named "aftershock X.Y.Z", with the changelog notes in plain English.
5. Update the pinned install line in `README.md` and `docs/ci.md`.

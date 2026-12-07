# Releases

RAMTable publishes through TestPyPI before PyPI. This page records the
version policy, release steps, and the versions each branch and package
index report.

## Contents

- [Version policy](#version-policy)
- [Versioning](#versioning)
- [Preparing a release](#preparing-a-release)
- [Build distributions](#build-distributions)
- [Documentation deployment](#documentation-deployment)
- [Current state](#current-state)

## Version policy

| Branch | Version form | Example | Published to |
|---|---|---|---|
| `dev` | `X.Y.ZdevN` between releases, `X.Y.Z` for a release bump | `0.4.0dev0`, `0.4.0` | nothing |
| `test_pypi` | `X.Y.ZrcN` or `X.Y.Z` | `0.4.0rc0`, `0.4.0` | TestPyPI |
| `main` | `X.Y.Z` | `0.4.0` | PyPI |

`MAJOR.MINOR.PATCH` follows semantic versioning:

- `PATCH` for compatible fixes;
- `MINOR` for compatible functionality;
- `MAJOR` for breaking API or behavior changes.

`pyproject.toml` holds the current version. Development versions are never
published. TestPyPI accepts release candidates and stable versions; PyPI
accepts stable versions only.

## Versioning

`pyproject.toml` `project.version` is the only source of truth. The
installed package exposes the version as `ramtable.__version__` through its
distribution metadata. The README uses a dynamic PyPI badge. `CHANGELOG.md`
records releases and is the only other file with version numbers.

## Preparing a release

1. On `dev`, update `project.version` in `pyproject.toml`. This is the only
   place where the current version is defined. Add the corresponding
   section to `CHANGELOG.md`.
2. Check that the README and documentation describe current behavior. The
   README must not contain a hardcoded version.
3. Run the example, the test suite, and the build checks.
4. Build and inspect the wheel and source distribution.
5. Open a pull request from `dev` to `test_pypi`. The pull request validates
   and builds the distributions without publishing. Merging it publishes the
   validated artifact to TestPyPI.
6. Test the release candidate. To publish the final stable version, set the
   stable `X.Y.Z` version on `dev`, open another pull request to
   `test_pypi`, and merge it so the stable artifact is also tested on
   TestPyPI.
7. Open a pull request from `test_pypi` to `main`. Merging it publishes the
   validated artifact to PyPI.

Publication uses PyPI Trusted Publishing with GitHub Actions OIDC. It needs
no API tokens or repository secrets; you configure the publisher and
environment on PyPI and TestPyPI. See the workflow files in
`.github/workflows/` for the exact behavior.

## Build distributions

The build backend declared in `pyproject.toml` is Hatchling. With `build`
installed, build a wheel and source distribution from the repository root:

```bash
python -m build
```

The build writes artifacts to `dist/`. Check that the wheel contains the
`ramtable` package and that its metadata reports the intended version.

## Documentation deployment

GitHub Pages serves the site from the `docs.yml` workflow. Set the Pages
source to GitHub Actions in the repository settings. The workflow deploys
only from `main`, and pull requests to `main` build without deploying.

The daily schedule refreshes release metadata. `docs-notify.yml` dispatches
a build from `main` when `dev` or `test_pypi` changes `pyproject.toml`. It
does not check out or run code from those branches. The first deploy needs
`zensical.toml` and `docs/` on `main`, so promote the documentation before
you change the Pages source. Require the Docs check in the `main` branch
protection rules so a broken build cannot merge.

## Current state

The documentation build regenerates this section. Branch versions come from
Git. Package versions come from the PyPI and TestPyPI JSON APIs. A failed
request labels the data as unavailable and does not stop the build.

--8<-- "docs/_generated/release-metadata.md"

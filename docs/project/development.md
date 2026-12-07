# Development

Repository layout, local workflow, and documentation build. The
[releases page](releases.md) covers versioning and publication. Nothing here
changes the RAMTable API.

## Contents

- [Project layout](#project-layout)
- [Set up a local environment](#set-up-a-local-environment)
- [Build the documentation](#build-the-documentation)
- [Internal helpers](#internal-helpers)
- [Project status](#project-status)

## Project layout

```text
.
├── .github/
│   └── workflows/
│       ├── docs-notify.yml
│       ├── docs.yml
│       ├── publish-test.yml
│       ├── publish.yml
│       └── tests.yml
├── AGENTS.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── pyproject.toml
├── README.md
├── zensical.toml
├── src/
│   └── ramtable/
│       ├── __init__.py
│       ├── columns.py
│       ├── py.typed
│       ├── rows.py
│       ├── table.py
│       └── types.py
├── docs/
│   ├── guide/
│   │   ├── index.md
│   │   └── installation.md
│   ├── reference/
│   │   ├── api/
│   │   │   ├── columns.md
│   │   │   ├── rows.md
│   │   │   ├── table.md
│   │   │   └── types.md
│   │   ├── errors.md
│   │   ├── index.md
│   │   └── types-and-validation.md
│   ├── project/
│   │   ├── changelog.md
│   │   ├── contributing.md
│   │   ├── deprecation.md
│   │   ├── development.md
│   │   ├── guarantees.md
│   │   ├── license.md
│   │   └── releases.md
│   ├── stylesheets/
│   │   └── extra.css
│   ├── index.md
│   └── requirements.txt
├── scripts/
│   ├── check_built_site.py
│   └── generate_release_metadata.py
├── examples/
│   ├── inventory.py
│   ├── inventory_populated.py
│   └── quick_start.py
├── tests/
│   ├── conftest.py
│   └── test_*.py
└── my_test.py            # local example, ignored by Git
```

- `src/ramtable/`: installable package implementation.
- `tests/`: pytest suite covering the public API and its behavior.
- `my_test.py`: optional local example of basic library usage; it is not
  tracked by Git.
- `docs/`: landing page, installation steps, user guide, API reference,
  validation rules, and project pages.
- `docs/reference/api/`: class pages generated from the package docstrings.
- `docs/project/`: development guide, release policy, deprecation policy,
  1.0 guarantees, changelog, contribution guide, and license. The changelog,
  contribution, and license pages include the matching files from the
  repository root.
- `zensical.toml`: site configuration for Zensical.
- `scripts/check_built_site.py`: verifies links and anchors in the built site.
- `scripts/generate_release_metadata.py`: reads the declared versions from
  Git, queries PyPI and TestPyPI, and writes the generated files for the
  releases page. The outputs are ignored by Git and recreated on every build.
- `examples/inventory.py`: the empty inventory table used by the rows guide.
  The documentation build includes and executes it.
- `examples/inventory_populated.py`: the inventory table with sample rows used
  by the filtering and update guides.
- `examples/quick_start.py`: the quick start shown on the site home page. The
  documentation build executes it, and continuous integration runs it against
  the built wheel.
- `CONTRIBUTING.md`: contribution guidelines.
- `LICENSE`: MIT license text.
- `AGENTS.md`: guidance for contributors using AI coding tools. It does not
  replace `CONTRIBUTING.md`.
- `pyproject.toml`: project metadata, development dependencies, and tool
  configuration.
- `.github/workflows/`: continuous integration and publication workflows.

## Set up a local environment

Use Python 3.11 or later. Install the project in editable mode with the
development dependencies:

```bash
python -m pip install --editable ".[dev]"
```

Run the linter and the test suite from the repository root:

```bash
python -m ruff check .
python -m pytest
```

To include coverage information:

```bash
python -m pytest --cov=ramtable --cov-report=term-missing
```

Run the example from the repository root:

```bash
python my_test.py
```

The script prints the result of each operation.

## Build the documentation

The documentation uses Zensical, mkdocstrings, and markdown-exec. The
executable examples import RAMTable, so install the package in the same
environment. Install the pinned documentation dependencies and the package in
a separate virtual environment:

```bash
python -m venv .venv-docs
source .venv-docs/bin/activate
python -m pip install -r docs/requirements.txt
python -m pip install --editable .
```

From the repository root, generate the release metadata and build the site
in strict mode:

```bash
python scripts/generate_release_metadata.py
zensical build --strict --clean
```

The generator reads `pyproject.toml` from `origin/main`, `origin/dev`, and
`origin/test_pypi`. A missing branch or an unreachable index leaves that
entry marked unavailable; the build still succeeds. Fetch all branches
before a local build if you want the current versions on every row.

The build writes to `site/`. Verify links, anchors, and assets:

```bash
python scripts/check_built_site.py
```

Strict mode reports Markdown problems, but it does not inspect links that
arrive through snippets. The checker reads the generated HTML and covers
those links.

GitHub Actions runs the test suite, byte-compilation, and import checks on
every supported Python version, plus Ruff in a dedicated job. It also builds
the wheel, installs it into a clean virtual environment, and runs
`examples/quick_start.py`. Release pull
requests get package validation too. The docs workflow validates pull
requests to `main` and deploys from `main`; a notifier rebuilds the site when
`dev` or `test_pypi` changes `pyproject.toml`. Run the tests before
releasing.

## Internal helpers

Implementation details outside the stable API. They are not part of the
generated class pages:

- `Columns._MISSING`: sentinel for an omitted `fill_value` or `default` in
  `Columns.add`. It is internal and not part of the public API; passing it
  directly is not supported.
- `Columns._validate_name(name)`: checks that a name is a non-empty string
  containing non-whitespace characters; raises `ValueError` otherwise.
- `Columns._validate_type(column_type)`: checks an annotation with
  `TypeValidator`; raises `TypeError` if unsupported.
- `Rows._validate(row)`: checks the object type, the exact set of columns,
  and each value; raises `TypeError` or `ValueError` depending on the
  failure.
- `Rows._prepare(row)`: returns a validated copy of a row with insert
  defaults applied. Shared by `insert` and `insert_many`.
- `Rows._filter(where)`: validates a condition mapping and returns the
  stored rows that match it. Shared by `filter`, `delete`, and `update`;
  returned rows are internal references, not copies.
- `Columns._insert_defaults(provided)`: returns deep copies of the insert
  defaults for columns not listed in `provided`. `Rows.insert` and
  `Rows.insert_many` pass the columns already present in the row.

## Project status

RAMTable has a stable 1.0 contract, described on the
[1.0 guarantees](guarantees.md) page. Document new capabilities in the
changelog and API reference when they ship. Future plans are not compatibility
guarantees.

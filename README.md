# RAMTable

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
[![PyPI](https://img.shields.io/pypi/v/ramtable)](https://pypi.org/project/ramtable/)
[![TestPyPI](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Ftest.pypi.org%2Fpypi%2Framtable%2Fjson&label=TestPyPI&query=%24.info.version&color=blue)](https://test.pypi.org/project/ramtable/)
[![Tests](https://github.com/thiagostilo2121/ramtable_py/actions/workflows/tests.yml/badge.svg?branch=dev)](https://github.com/thiagostilo2121/ramtable_py/actions/workflows/tests.yml)
[![XERJ Corpus Hub contributor](https://hub.xerj.org/contributors/thiagostilo2121/badge.svg)](https://hub.xerj.org/contributors/thiagostilo2121)

**Typed in-memory tables for Python.** Declare a schema, and RAMTable
validates every row. It has no runtime dependencies. Data stays in memory:
no SQL, no disk, no server.

## Installation

RAMTable requires Python 3.11 or later. Install the stable release:

```bash
python -m pip install ramtable
```

Pre-releases live on TestPyPI. The [installation guide] covers that index
and local checkouts.

[installation guide]: https://thiagostilo2121.github.io/ramtable_py/guide/installation/

## Quick start

```python
from ramtable import Table

people = Table(
    name="people",
    columns={"id": int, "name": str, "age": int},
)

people.rows.insert({"id": 1, "name": "Ada", "age": 36})
people.rows.insert({"id": 2, "name": "Linus", "age": 28})

print(people.rows.get_column("name"))
# ['Ada', 'Linus']

older = people.rows.filter({"age": {">": 30}})
print([row["name"] for row in older])
# ['Ada']
```

## Documentation

| Start here | Look up |
| --- | --- |
| [User guide](https://thiagostilo2121.github.io/ramtable_py/guide/) | [API reference](https://thiagostilo2121.github.io/ramtable_py/reference/) |
| [Errors](https://thiagostilo2121.github.io/ramtable_py/reference/errors/) | [Types and validation](https://thiagostilo2121.github.io/ramtable_py/reference/types-and-validation/) |
| [Releases](https://thiagostilo2121.github.io/ramtable_py/project/releases/) | [Changelog](https://thiagostilo2121.github.io/ramtable_py/project/changelog/) |

## Project

- [Contributing](https://thiagostilo2121.github.io/ramtable_py/project/contributing/)
- [Development](https://thiagostilo2121.github.io/ramtable_py/project/development/)
- [MIT License](https://github.com/thiagostilo2121/ramtable_py/blob/main/LICENSE)

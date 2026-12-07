# API reference

This reference documents each public symbol: `Table`, `Columns`, `Rows`,
`TypeValidator`, and the package version. The class pages are generated from
the package docstrings. The [user guide](../guide/index.md) introduces the
same API with examples.

```python
from ramtable import (
    Columns,
    Rows,
    Table,
    TypeValidator,
    __version__,
)
```

You normally create only a `Table`; it builds the matching `Columns` and
`Rows` and exposes them as `table.columns` and `table.rows`.

## Class reference

- [`Table`](api/table.md): named in-memory table with a typed schema and
  rows.
- [`Columns`](api/columns.md): schema operations, including add, remove,
  update, and insert defaults.
- [`Rows`](api/rows.md): row operations, filter conditions, and retrieval
  methods.
- [`TypeValidator`](api/types.md): runtime checks for supported annotations
  and values.

`Table` coordinates `Columns` and `Rows` and shares one record store between
them. Data lives only in memory. The [errors reference](errors.md) lists
every exception and the methods that raise it. The user guide documents the
[copy rules for rows and defaults](../guide/rows.md#copies-and-mutable-values).

RAMTable ships a `py.typed` marker, so type checkers read the annotations
from the installed package.

## Return values

| Method | Returns |
|---|---|
| `insert()`, `insert_many()` | `None` / number of inserted rows |
| `remove()`, `pop()` | `None` / removed row |
| `update()`, `delete()` | number of affected rows |
| `clear()` | `None` |

`insert()` and `remove()` return `None`. `insert_many()` returns the number
of rows it inserted. `pop()` returns the removed row. `update()` and
`delete()` return the number of rows they changed or deleted, including
zero. `clear()` returns `None`.

## Package version

```python
from ramtable import __version__
```

`__version__` is the version of the installed distribution, read from its
package metadata. It matches `project.version` in `pyproject.toml` and the
artifact built from it. In a source checkout that has not been installed,
it is `"0+unknown"`.

# RAMTable

RAMTable stores typed rows in memory. You declare a schema, and the table
validates every value you insert or update. It has no runtime dependencies.
Data lives as long as the process: RAMTable executes no SQL and writes
nothing to disk. See [where RAMTable fits](guide/index.md#where-it-fits)
for a comparison with lists, dictionaries, and SQL databases.

## Features

- **Explicit schema and validation:** every row must contain every column
  without an insert default, and each value must match its declared type.
- **Row operations:** insert, retrieve, update, filter, and delete. One
  condition format powers `update`, `filter`, and `delete`, with comparison,
  membership, and string operators.
- **Insert defaults and schema changes:** declare defaults for optional
  columns, and add, remove, or retype columns while accounting for existing
  rows.
- **Zero dependencies:** install the package and start.

## Installation

RAMTable requires Python 3.11 or later. Install the stable release:

```bash
python -m pip install ramtable
```

[Installation](guide/installation.md) covers pre-releases and local
checkouts.

## Quick start

Create a table, insert rows, update one, and filter the rest:

```python exec="on" source="above" result="text"
--8<-- "examples/quick_start.py"
```

The documentation build executes this example, so the output above matches the
code in the repository.

[Start with the user guide](guide/index.md) or read the
[API reference](reference/index.md).

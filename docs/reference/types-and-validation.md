# Types and validation

RAMTable checks annotations when you create or change a schema. It checks
values when you insert or update rows. The checks run at runtime, and
RAMTable never converts data. Each API page lists the checks for its methods;
the [errors reference](errors.md) maps failures to exceptions.

## Supported annotations

### Classes and general types

RAMTable accepts any Python class:

```python
int
str
bool
bytes
object
```

Simple class checks use `isinstance`, so subclass rules apply: `True`
matches `int` because `bool` subclasses `int`.

The following are also supported:

- `Any`: accepts any value.
- `None`: accepts only the `None` object.
- `type[T]`: accepts class objects that are subclasses of `T`.
- `type[Any]`: accepts any class object, including `object`.

For `type[T]`, `T` must be a class suitable for `isinstance`/`issubclass`,
except when `T` is `Any`.

### Unions

Use either `typing.Union` or Python's union syntax:

```python
str | None
int | float
```

A value must satisfy at least one alternative, and every alternative must be
a supported type.

### `Annotated`

`Annotated` validates its base type:

```python
from typing import Annotated

Annotated[int, "positive id"]
```

> [!NOTE]
> RAMTable ignores metadata: it runs no validators and enforces no
> constraints. `Annotated[int, ...]` validates like `int`.

### `Literal`

RAMTable supports non-empty `Literal` annotations:

```python
from typing import Literal

Literal["pending", "ready"]
Literal[1, 2, 3]
```

A value matches when it is equal to one of the options and has the exact
same type. For example, `True` does not match `Literal[1]`, even though
`True == 1`.

### Collections

RAMTable supports parameterized and unparameterized forms of:

| Annotation | Rule for parameterized forms |
|---|---|
| `list[T]` | The value must be a list, and every item must match `T`. |
| `set[T]`, `Set[T]` | The value must be a `set`, and every item must match `T`. |
| `frozenset[T]` | The value must be a `frozenset`, and every item must match `T`. |
| `Sequence[T]` | The value must satisfy `collections.abc.Sequence`, and every item must match `T`. |
| `AbstractSet[T]` | The value must satisfy `collections.abc.Set` (for example, a `set` or `frozenset`), and every item must match `T`. |
| `dict[K, V]` | The value must be a `dict`; keys and values are validated recursively. |
| `Mapping[K, V]` | The value must satisfy `collections.abc.Mapping`; keys and values are validated recursively. |

Unparameterized forms (such as `list` or `dict`) check the container class
without inspecting its elements. An empty subscript such as `dict[()]` or
`list[()]` behaves like the unparameterized form. An empty container of the
right class satisfies a parameterized form; it has no elements to contradict
the annotation.

Parameterized sequences and sets accept one type argument. Mappings accept
two type arguments.

### Tuples

Tuples can be checked without parameters, with fixed positional types, or
with one repeated element type:

```python
tuple
tuple[int, str]
tuple[int, ...]
tuple[()]
```

- `tuple[int, str]` requires length two and checks each position against
  its corresponding type.
- `tuple[int, ...]` permits any length and checks every item as `int`.
- `tuple` checks only that the value is a tuple.
- `tuple[()]` accepts only the empty tuple.

## Checking annotation support

`TypeValidator.is_supported_type(annotation)` reports whether RAMTable
understands an annotation form. `Table` and `Columns` use this check when
creating or changing a schema. Declaring an unsupported form as a column
type raises `TypeError`.

The annotation form matters. A type existing in the `typing` module does not
mean RAMTable implements its semantics.



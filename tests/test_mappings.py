"""Tests for accepting any mapping as schema, row, or condition input."""

from collections import UserDict
from types import MappingProxyType

import pytest

from ramtable import Columns, Table


def test_table_accepts_mappings_for_columns_and_defaults():
    table = Table(
        "signals",
        MappingProxyType({"id": int, "active": bool}),
        UserDict({"active": True}),
    )

    table.rows.insert({"id": 1})

    assert table.columns.get_all() == {"id": int, "active": bool}
    assert table.rows.get_one(0) == {"id": 1, "active": True}


def test_table_copies_mapping_schema():
    columns = UserDict({"id": int})

    table = Table("items", columns)
    columns["extra"] = str

    assert table.columns.get_all() == {"id": int}


def test_columns_accepts_mappings_directly():
    columns = Columns(
        MappingProxyType({"id": int}),
        [],
        UserDict(),
    )

    assert columns.get_all() == {"id": int}
    assert columns.get_defaults() == {}


def test_insert_accepts_a_mapping_and_stores_a_plain_dictionary(empty_table):
    empty_table.rows.insert(UserDict({"id": 1, "name": "Ada"}))

    stored = empty_table.rows.get_one(0)

    assert type(stored) is dict
    assert stored == {"id": 1, "name": "Ada"}


def test_insert_copies_a_mapping_shallowly():
    table = Table("items", {"id": int, "tags": list[str]})
    tags = ["original"]

    table.rows.insert(MappingProxyType({"id": 1, "tags": tags}))
    tags.append("changed")

    assert table.rows.get_one(0)["tags"] == ["original", "changed"]


def test_insert_many_accepts_mappings(empty_table):
    rows = [
        UserDict({"id": 1, "name": "Ada"}),
        MappingProxyType({"id": 2, "name": "Linus"}),
    ]

    assert empty_table.rows.insert_many(rows) == 2
    assert empty_table.rows.get_column("id") == [1, 2]


def test_remove_accepts_a_mapping(people_table):
    row = UserDict(
        {"id": 1, "name": "Ada", "age": 36, "active": True}
    )

    assert people_table.rows.remove(row) is None
    assert people_table.rows.get_column("id") == [2, 3]


def test_filter_accepts_mapping_conditions(people_table):
    where = MappingProxyType({"age": {"in": [28, 45]}, "active": False})

    assert people_table.rows.filter(where) == [
        {"id": 2, "name": "Linus", "age": 28, "active": False}
    ]


def test_filter_accepts_a_nested_mapping_operator_specification(
    people_table,
):
    where = MappingProxyType({"age": MappingProxyType({"==": 36})})

    assert people_table.rows.filter(where) == [
        {"id": 1, "name": "Ada", "age": 36, "active": True}
    ]


def test_delete_accepts_mapping_conditions(people_table):
    assert people_table.rows.delete(UserDict({"active": False})) == 1
    assert people_table.rows.get_column("id") == [1, 3]


def test_update_accepts_mappings(people_table):
    updated = people_table.rows.update(
        UserDict({"id": 1}),
        MappingProxyType({"active": False}),
    )

    assert updated == 1
    assert people_table.rows.get_one(0)["active"] is False


@pytest.mark.parametrize("row", [None, [], [("id", 1)], "id", 1])
def test_insert_rejects_input_that_is_not_a_mapping(empty_table, row):
    with pytest.raises(TypeError, match="must be a mapping"):
        empty_table.rows.insert(row)

    assert len(empty_table.rows) == 0


def test_remove_rejects_input_that_is_not_a_mapping(people_table):
    with pytest.raises(TypeError, match="must be a mapping"):
        people_table.rows.remove([])

    assert len(people_table.rows) == 3


@pytest.mark.parametrize("where", [None, [], [("id", 1)], "id", 1, {}])
def test_filter_rejects_conditions_that_are_not_a_mapping(
    people_table, where
):
    with pytest.raises(ValueError, match="must be a non-empty mapping"):
        people_table.rows.filter(where)


@pytest.mark.parametrize("values", [None, [], [("id", 1)], "id", 1, {}])
def test_update_rejects_values_that_are_not_a_mapping(people_table, values):
    with pytest.raises(ValueError, match="must be a non-empty mapping"):
        people_table.rows.update(where={"id": 1}, values=values)


def test_table_rejects_columns_that_are_not_a_mapping():
    with pytest.raises(ValueError, match="must be a non-empty mapping"):
        Table("items", [("id", int)])


def test_table_rejects_defaults_that_are_not_a_mapping():
    with pytest.raises(TypeError, match="must be a mapping"):
        Table("items", {"id": int}, defaults=[("id", 1)])

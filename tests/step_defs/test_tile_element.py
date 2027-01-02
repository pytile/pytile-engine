"""Step definitions for TileElement registration and instantiation tests."""

import ast
from typing import Any

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from pytile_engine.core.tile_element import TileElement

scenarios("../features/tile_element.feature")


def _parse_value(raw: str) -> Any:
    """Parse a Gherkin data table string into a Python literal or string."""
    if raw == "None":
        return None
    try:
        return ast.literal_eval(raw)
    except ValueError, SyntaxError:
        return raw


def _define_subclass(name: str, attrs: dict[str, Any]) -> type[TileElement]:
    """Dynamically define a TileElement subclass with the given attributes."""
    return type(name, (TileElement,), attrs)


@pytest.fixture
def context() -> dict[str, Any]:
    """Store shared scenario state."""
    return {"classes": {}}


@given("a fresh TileElement registry")
def fresh_registry(context: dict[str, Any]) -> None:
    """Clear the TileElement registry before the scenario runs."""
    TileElement.registry.clear()
    context["classes"] = {}


@given(
    parsers.parse(
        'a TileElement subclass "{name}" with id {tile_id:d} and display_name "{display_name}"'
    )
)
@when(
    parsers.parse(
        'I define a TileElement subclass "{name}" with id {tile_id:d} and display_name "{display_name}"'
    )
)
def define_subclass_with_display_name(
    context: dict[str, Any],
    name: str,
    tile_id: int,
    display_name: str,
) -> None:
    """Define a TileElement subclass with an ID and display name."""
    cls = _define_subclass(name, {"id": tile_id, "display_name": display_name})
    context["classes"][name] = cls


@given(
    parsers.parse('a TileElement subclass "{name}" with id {tile_id:d} and attributes:')
)
def define_subclass_with_attributes(
    context: dict[str, Any],
    name: str,
    tile_id: int,
    datatable: list[list[str]],
) -> None:
    """Define a TileElement subclass with an ID and table-provided attributes."""
    attrs: dict[str, Any] = {"id": tile_id}
    for key, raw_value in datatable:
        attrs[key] = _parse_value(raw_value)
    cls = _define_subclass(name, attrs)
    context["classes"][name] = cls


@when(parsers.parse('I create a "{name}" instance at position ({x:d}, {y:d})'))
def create_instance(
    context: dict[str, Any],
    name: str,
    x: int,
    y: int,
) -> None:
    """Instantiate a previously defined TileElement subclass at a position."""
    cls = context["classes"][name]
    context["instance"] = cls(position=(x, y))


@when(
    parsers.parse('I attempt to define a TileElement subclass "{name}" without an id')
)
def attempt_define_without_id(context: dict[str, Any], name: str) -> None:
    """Attempt to define a TileElement subclass missing an id and record any error."""
    try:
        _define_subclass(name, {})
        context["error"] = None
    except ValueError as exc:
        context["error"] = exc


@when(
    parsers.parse(
        'I attempt to define a TileElement subclass "{name}" with id {tile_id:d}'
    )
)
def attempt_define_with_duplicate_id(
    context: dict[str, Any],
    name: str,
    tile_id: int,
) -> None:
    """Attempt to define a TileElement subclass with a given id and record any error."""
    try:
        _define_subclass(name, {"id": tile_id})
        context["error"] = None
    except ValueError as exc:
        context["error"] = exc


@then(
    parsers.parse('the registry contains id {tile_id:d} mapped to the "{name}" class')
)
def check_registry_contains(
    context: dict[str, Any],
    tile_id: int,
    name: str,
) -> None:
    """Assert the registry maps the given ID to the defined subclass."""
    assert tile_id in TileElement.registry
    assert TileElement.registry[tile_id] is context["classes"][name]


@then("the instance has the following attributes:")
def check_instance_attributes(
    context: dict[str, Any],
    datatable: list[list[str]],
) -> None:
    """Assert the instance matches every attribute listed in the data table."""
    instance = context["instance"]
    for attr_name, raw_expected in datatable:
        expected = _parse_value(raw_expected)
        assert getattr(instance, attr_name) == expected


@then(parsers.parse('a ValueError is raised mentioning "{substring}"'))
def check_value_error(context: dict[str, Any], substring: str) -> None:
    """Assert a ValueError containing the expected message was raised."""
    error = context.get("error")
    assert isinstance(error, ValueError)
    assert substring in str(error)

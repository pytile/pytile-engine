"""Step definitions for TextureManager caching and lookup tests."""

from typing import Any
from unittest.mock import MagicMock

import moderngl
import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from pytile_engine.renderer.texture_manager import TextureManager

scenarios("../features/texture_manager.feature")


@pytest.fixture
def context() -> dict[str, Any]:
    """Store shared scenario state."""
    return {"results": []}


@given("a fresh TextureManager with a mocked loader")
def fresh_texture_manager(context: dict[str, Any]) -> None:
    """Create a fresh singleton TextureManager backed by a mock context and loader."""
    TextureManager._instance = None
    ctx = MagicMock(spec=moderngl.Context)
    loader = MagicMock(side_effect=lambda _path: MagicMock(spec=moderngl.Texture))
    context["ctx"] = ctx
    context["loader"] = loader
    context["manager"] = TextureManager(ctx=ctx, loader=loader)
    context["second_manager"] = None
    context["results"] = []
    context["error"] = None


@when(parsers.parse('I load texture "{key}" from path "{path}"'))
def load_texture(context: dict[str, Any], key: str, path: str) -> None:
    """Load a texture through the manager and record the return value."""
    result = context["manager"].load(key, path)
    context["results"].append(result)


@when(parsers.parse('I try to get texture "{key}"'))
def try_get_texture(context: dict[str, Any], key: str) -> None:
    """Attempt to retrieve a texture and capture any raised KeyError."""
    try:
        context["results"].append(context["manager"].get(key))
        context["error"] = None
    except KeyError as exc:
        context["error"] = exc


@then(parsers.parse("the loader was called {count:d} time"))
def check_loader_call_count(context: dict[str, Any], count: int) -> None:
    """Assert the loader was invoked the expected number of times."""
    assert context["loader"].call_count == count


@then(parsers.parse('getting texture "{key}" returns the cached texture'))
def check_get_returns_cached(context: dict[str, Any], key: str) -> None:
    """Assert get() returns the same object returned by load()."""
    assert context["manager"].get(key) is context["results"][-1]


@then("both calls return the exact same texture object")
def check_both_calls_same_object(context: dict[str, Any]) -> None:
    """Assert two load calls returned the identical texture instance."""
    assert len(context["results"]) == 2
    assert context["results"][0] is context["results"][1]


@when("I create another TextureManager reference")
def create_another_reference(context: dict[str, Any]) -> None:
    """Instantiate a second TextureManager reference."""
    context["second_manager"] = TextureManager()


@then("both references point to the exact same TextureManager instance")
def check_same_manager_instance(context: dict[str, Any]) -> None:
    """Assert both TextureManager references are the identical object."""
    assert context["manager"] is context["second_manager"]


@then(
    parsers.parse(
        'getting texture "{key}" from the second reference returns the cached texture'
    )
)
def check_second_reference_returns_cached(context: dict[str, Any], key: str) -> None:
    """Assert get() on the second reference returns the cached texture."""
    assert context["second_manager"].get(key) is context["results"][-1]


@then("a KeyError is raised")
def check_key_error_raised(context: dict[str, Any]) -> None:
    """Assert a KeyError was raised by the preceding step."""
    assert isinstance(context["error"], KeyError)

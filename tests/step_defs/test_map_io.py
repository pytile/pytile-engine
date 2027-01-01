"""Step definitions for map serialization feature tests."""

from pathlib import Path
from typing import Any

import numpy as np
import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from pytile_engine.core.grid import Grid, Terrain
from pytile_engine.io.map_io import load_map, save_map

scenarios("../features/map_io.feature")


@pytest.fixture
def context(tmp_path: Path) -> dict[str, Any]:
    """Store shared scenario state and map file path."""
    return {"map_path": tmp_path / "map.npz"}


@given(parsers.parse("a grid with width {width:d} and height {height:d}"))
def create_grid(context: dict[str, Any], width: int, height: int) -> None:
    """Create a grid with the specified dimensions."""
    context["grid"] = Grid(width, height)


@given(parsers.parse("the tile at ({x:d}, {y:d}) is {terrain_name}"))
def set_tile_terrain(
    context: dict[str, Any],
    x: int,
    y: int,
    terrain_name: str,
) -> None:
    """Set the terrain type at the given tile coordinates."""
    context["grid"].set_tile(x, y, Terrain[terrain_name])


@when("I save the grid to a map file and load it back")
def save_and_load_grid(context: dict[str, Any]) -> None:
    """Save the grid to disk and load it into context."""
    map_path: Path = context["map_path"]
    save_map(context["grid"], map_path)
    context["loaded_grid"] = load_map(map_path)


@when("I save the grid to a map file")
def save_grid(context: dict[str, Any]) -> None:
    """Save the grid to disk."""
    save_map(context["grid"], context["map_path"])


@then(
    parsers.parse("the loaded grid should have width {width:d} and height {height:d}")
)
def check_loaded_dimensions(context: dict[str, Any], width: int, height: int) -> None:
    """Assert the loaded grid dimensions match expected values."""
    loaded: Grid = context["loaded_grid"]
    assert loaded.width == width
    assert loaded.height == height


@then(parsers.parse("the loaded tile at ({x:d}, {y:d}) should be {terrain_name}"))
def check_loaded_tile(
    context: dict[str, Any],
    x: int,
    y: int,
    terrain_name: str,
) -> None:
    """Assert the loaded tile has the expected terrain type."""
    loaded: Grid = context["loaded_grid"]
    assert loaded.get_tile(x, y) == Terrain[terrain_name]


@then("all other tiles should match the original grid")
def check_remaining_tiles(context: dict[str, Any]) -> None:
    """Assert all tiles in the loaded grid match the original grid."""
    original: Grid = context["grid"]
    loaded: Grid = context["loaded_grid"]
    assert np.array_equal(loaded.tiles, original.tiles)


@then("the map file should exist")
def check_map_file_exists(context: dict[str, Any]) -> None:
    """Assert the saved map file exists on disk."""
    assert context["map_path"].exists()

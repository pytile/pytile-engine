import numpy as np
from pytest_bdd import given, parsers, scenarios, then, when

from pytile_engine.core.grid import Grid, Terrain
from pytile_engine.renderer.tile_buffer import build_tile_instances, terrain_color

scenarios("../features/tile_renderer.feature")


@given(
    parsers.parse("a grid with width {width:d} and height {height:d}"),
    target_fixture="grid",
)
def new_grid(width: int, height: int) -> Grid:
    return Grid(width, height)


@given(parsers.parse("the tile at ({x:d}, {y:d}) is {terrain}"))
def set_tile(grid: Grid, x: int, y: int, terrain: str) -> None:
    grid.set_tile(x, y, Terrain[terrain])


@when("I build the tile instance buffer", target_fixture="buffer")
def build_buffer(grid: Grid) -> np.ndarray:
    return build_tile_instances(grid)


@then("the buffer should be a numpy float32 array")
def check_float32(buffer: np.ndarray) -> None:
    assert isinstance(buffer, np.ndarray)
    assert buffer.dtype == np.float32


@then(parsers.parse("the buffer should contain {count:d} tile instances"))
def check_instance_count(buffer: np.ndarray, count: int) -> None:
    assert buffer.shape[0] == count


@then(parsers.parse("each instance should have {floats:d} floats (x, y, r, g, b, a)"))
def check_instance_stride(buffer: np.ndarray, floats: int) -> None:
    assert buffer.shape[1] == floats


@then(
    parsers.parse(
        "the tile instance at ({x:d}, {y:d}) should have a distinct color from {terrain}"
    )
)
def check_distinct_color(
    grid: Grid, buffer: np.ndarray, x: int, y: int, terrain: str
) -> None:
    idx = y * grid.width + x
    instance_color = buffer[idx, 2:6]
    assert not np.array_equal(instance_color, terrain_color(Terrain[terrain]))

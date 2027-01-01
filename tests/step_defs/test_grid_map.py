import numpy as np
from pytest_bdd import given, parsers, scenarios, then, when

from pytile_engine.core.grid import Grid, Terrain

scenarios("../features/grid_map.feature")


@given(
    parsers.parse("a new grid with width {width:d} and height {height:d}"),
    target_fixture="grid",
)
def new_grid(width: int, height: int) -> Grid:
    return Grid(width, height)


@when(parsers.parse("I set the tile at ({x:d}, {y:d}) to {terrain}"))
def set_tile(grid: Grid, x: int, y: int, terrain: str) -> None:
    grid.set_tile(x, y, Terrain[terrain])


@then(parsers.parse("the grid dimensions should be {width:d} by {height:d}"))
def check_dimensions(grid: Grid, width: int, height: int) -> None:
    assert (grid.width, grid.height) == (width, height)


@then(
    parsers.parse(
        "the underlying tile storage should be a numpy array with shape {rows:d} by {cols:d}"
    )
)
def check_storage(grid: Grid, rows: int, cols: int) -> None:
    assert isinstance(grid.tiles, np.ndarray)
    assert grid.tiles.shape == (rows, cols)


@then(parsers.parse("the tile at ({x:d}, {y:d}) should be {terrain}"))
def check_tile(grid: Grid, x: int, y: int, terrain: str) -> None:
    assert grid.get_tile(x, y) == Terrain[terrain]


@then(parsers.parse("({x:d}, {y:d}) should be inside the map bounds"))
def check_in_bounds(grid: Grid, x: int, y: int) -> None:
    assert grid.in_bounds(x, y) is True


@then(parsers.parse("({x:d}, {y:d}) should be outside the map bounds"))
def check_out_of_bounds(grid: Grid, x: int, y: int) -> None:
    assert grid.in_bounds(x, y) is False


@then(
    parsers.parse(
        "the neighbors of ({x:d}, {y:d}) should be ({x1:d}, {y1:d}) and ({x2:d}, {y2:d})"
    )
)
def check_two_neighbors(
    grid: Grid, x: int, y: int, x1: int, y1: int, x2: int, y2: int
) -> None:
    assert grid.neighbors(x, y) == [(x1, y1), (x2, y2)]


@then(
    parsers.parse(
        "the neighbors of ({x:d}, {y:d}) should be ({x1:d}, {y1:d}), ({x2:d}, {y2:d}), ({x3:d}, {y3:d}), and ({x4:d}, {y4:d})"
    )
)
def check_four_neighbors(
    grid: Grid,
    x: int,
    y: int,
    x1: int,
    y1: int,
    x2: int,
    y2: int,
    x3: int,
    y3: int,
    x4: int,
    y4: int,
) -> None:
    assert grid.neighbors(x, y) == [(x1, y1), (x2, y2), (x3, y3), (x4, y4)]

"""2D strategy map grid model."""

from enum import IntEnum
from math import floor

import numpy as np


class Terrain(IntEnum):
    """Terrain types available on the map grid."""

    PLAINS = 0
    WATER = 1


class Grid:
    """2D tile grid backed by a NumPy array."""

    def __init__(self, width: int, height: int) -> None:
        """Initialize a 2D map grid filled with plains."""
        self.width = width
        self.height = height
        self.tiles = np.full((height, width), Terrain.PLAINS, dtype=np.uint8)

    def in_bounds(self, x: int, y: int) -> bool:
        """Return whether the tile coordinates lie inside the grid."""
        return 0 <= x < self.width and 0 <= y < self.height

    def get_tile(self, x: int, y: int) -> Terrain:
        """Return the terrain type at the given tile coordinates."""
        return Terrain(self.tiles[y, x])

    def set_tile(self, x: int, y: int, terrain: Terrain) -> None:
        """Set the terrain type at the given tile coordinates."""
        self.tiles[y, x] = terrain

    def neighbors(self, x: int, y: int) -> list[tuple[int, int]]:
        """Return the in-bounds orthogonal neighbor coordinates."""
        return [
            (x + dx, y + dy)
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))
            if self.in_bounds(x + dx, y + dy)
        ]


def world_to_tile(
    world_x: float,
    world_y: float,
    grid: Grid,
) -> tuple[int, int] | None:
    """Convert world coordinates to in-bounds tile coordinates.

    Returns
    -------
    tuple[int, int] | None
        Tile coordinates ``(x, y)`` if inside the grid, else ``None``.
    """
    tx = floor(world_x)
    ty = floor(world_y)
    if grid.in_bounds(tx, ty):
        return (tx, ty)
    return None

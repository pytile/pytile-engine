"""Headless tile instance buffer builder."""

import numpy as np

from pytile_engine.core.grid import Grid, Terrain

TERRAIN_COLORS = np.array(
    [
        [0.45, 0.72, 0.30, 1.0],  # PLAINS
        [0.20, 0.45, 0.85, 1.0],  # WATER
    ],
    dtype=np.float32,
)


def build_tile_instances(grid: Grid) -> np.ndarray:
    """Build per-tile instance data for rendering the grid.

    Returns
    -------
    np.ndarray
        Float32 array of shape ``(width * height, 6)`` with columns
        ``(x, y, r, g, b, a)``.
    """
    ys, xs = np.indices((grid.height, grid.width), dtype=np.float32)
    instances = np.empty((grid.height, grid.width, 6), dtype=np.float32)
    instances[..., 0] = xs
    instances[..., 1] = ys
    instances[..., 2:] = TERRAIN_COLORS[grid.tiles]
    return instances.reshape(-1, 6)


def terrain_color(terrain: Terrain) -> np.ndarray:
    """Return the RGBA float32 color for the given terrain type."""
    return TERRAIN_COLORS[terrain]

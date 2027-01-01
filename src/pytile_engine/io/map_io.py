"""Compressed NumPy serialization for strategy map grids."""

from pathlib import Path

import numpy as np

from pytile_engine.core.grid import Grid

TERRAIN_KEY = "terrain"


def save_map(grid: Grid, path: Path) -> None:
    """Save a grid map to a compressed ``.npz`` file."""
    terrain = np.asarray(grid.tiles, dtype=np.uint8)
    with path.open("wb") as file:
        np.savez_compressed(file, **{TERRAIN_KEY: terrain})


def load_map(path: Path) -> Grid:
    """Load a grid map from a compressed ``.npz`` file."""
    with np.load(path) as data:
        terrain = np.asarray(data[TERRAIN_KEY], dtype=np.uint8).copy()
    height, width = terrain.shape
    grid = Grid(width, height)
    grid.tiles = terrain
    return grid

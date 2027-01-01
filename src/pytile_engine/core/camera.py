"""2D orthographic camera model."""

import numpy as np


class Camera2D:
    """2D orthographic camera with pan, zoom, and coordinate conversion."""

    def __init__(
        self,
        width: float,
        height: float,
        x: float = 0.0,
        y: float = 0.0,
        zoom: float = 1.0,
    ) -> None:
        """Initialize a 2D orthographic camera."""
        self.width = float(width)
        self.height = float(height)
        self.x = float(x)
        self.y = float(y)
        self.zoom = float(zoom)

    @property
    def position(self) -> tuple[float, float]:
        """Return the current camera center in world coordinates."""
        return (self.x, self.y)

    def pan(self, dx: float, dy: float) -> None:
        """Translate the camera position by the given world-space offset."""
        self.x += dx
        self.y += dy

    def zoom_by(self, factor: float) -> None:
        """Scale the camera zoom level by the given factor."""
        self.zoom *= factor

    def screen_to_world(self, sx: float, sy: float) -> tuple[float, float]:
        """Convert screen coordinates to world coordinates.

        Parameters
        ----------
        sx, sy : float
            Screen-space coordinates with origin at top-left.

        Returns
        -------
        tuple[float, float]
            Corresponding world-space coordinates.
        """
        wx = self.x + (sx - self.width * 0.5) / self.zoom
        wy = self.y - (sy - self.height * 0.5) / self.zoom
        return (wx, wy)

    def view_projection_matrix(self) -> np.ndarray:
        """Return the row-major orthographic view-projection matrix.

        Returns
        -------
        np.ndarray
            4x4 float32 transformation matrix.
        """
        sx = (2.0 * self.zoom) / self.width
        sy = (2.0 * self.zoom) / self.height
        return np.array(
            [
                [sx, 0.0, 0.0, -sx * self.x],
                [0.0, sy, 0.0, -sy * self.y],
                [0.0, 0.0, -1.0, 0.0],
                [0.0, 0.0, 0.0, 1.0],
            ],
            dtype=np.float32,
        )

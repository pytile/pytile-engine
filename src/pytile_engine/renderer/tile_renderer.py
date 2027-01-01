"""Instanced ModernGL tile map renderer."""

from pathlib import Path

import moderngl
import numpy as np

from pytile_engine.core.grid import Grid
from pytile_engine.renderer.tile_buffer import build_tile_instances

_SHADER_DIR = Path(__file__).parent / "shaders"
_UNIT_QUAD = np.array(
    [
        [0.0, 0.0],
        [1.0, 0.0],
        [0.0, 1.0],
        [1.0, 1.0],
    ],
    dtype=np.float32,
)


class TileRenderer:
    """Render a tile grid with a single instanced draw call."""

    def __init__(self, ctx: moderngl.Context, grid: Grid) -> None:
        """Create GPU resources for rendering a tile grid."""
        self.ctx = ctx
        self.program = ctx.program(
            vertex_shader=(_SHADER_DIR / "tile.vert").read_text(),
            fragment_shader=(_SHADER_DIR / "tile.frag").read_text(),
        )
        self.quad_vbo = ctx.buffer(_UNIT_QUAD.tobytes())

        instances = build_tile_instances(grid)
        self.instance_count = int(instances.shape[0])
        self.instance_vbo = ctx.buffer(instances.tobytes(), dynamic=True)
        self.vao = ctx.vertex_array(
            self.program,
            [
                (self.quad_vbo, "2f", "in_pos"),
                (self.instance_vbo, "2f 4f/i", "in_offset", "in_color"),
            ],
        )

    def update_grid(self, grid: Grid) -> None:
        """Refresh instance data from the given grid."""
        instances = build_tile_instances(grid)

        if instances.nbytes != self.instance_vbo.size:
            self.instance_vbo.orphan(instances.nbytes)

        self.instance_vbo.write(instances.tobytes())
        self.instance_count = int(instances.shape[0])

    def draw(
        self,
        view_proj: np.ndarray,
        hovered_tile: tuple[int, int] | None = None,
    ) -> None:
        """Render all grid tiles using the given view-projection matrix."""
        vp_col_major = np.ascontiguousarray(view_proj.T, dtype=np.float32)
        self.program["u_view_proj"].write(vp_col_major.tobytes())
        self.program["u_hovered_tile"].value = (
            hovered_tile if hovered_tile is not None else (-1, -1)
        )
        self.vao.render(moderngl.TRIANGLE_STRIP, instances=self.instance_count)

    def release(self) -> None:
        """Release all allocated GPU resources."""
        self.vao.release()
        self.instance_vbo.release()
        self.quad_vbo.release()
        self.program.release()

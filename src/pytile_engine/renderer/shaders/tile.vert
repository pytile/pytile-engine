#version 330 core

in vec2 in_pos;     // unit quad vertex position in [0, 1]
in vec2 in_offset;  // per-instance tile world origin (x, y)
in vec4 in_color;   // per-instance tile RGBA color

uniform mat4 u_view_proj;
uniform ivec2 u_hovered_tile;

out vec2 v_uv;      // local tile UV coordinates in [0, 1]
out vec4 v_color;   // passed-through tile RGBA color
out float v_hovered; // 1.0 when tile matches u_hovered_tile

void main() {
    v_uv = in_pos;
    v_color = in_color;
    ivec2 tile_coord = ivec2(floor(in_offset + 0.5));
    v_hovered = float(tile_coord == u_hovered_tile);
    vec2 world_pos = in_pos + in_offset;
    gl_Position = u_view_proj * vec4(world_pos, 0.0, 1.0);
}

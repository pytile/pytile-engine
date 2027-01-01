#version 330 core

in vec2 v_uv;       // local tile UV coordinates in [0, 1]
in vec4 v_color;    // tile base RGBA color
in float v_hovered; // 1.0 when tile is hovered

out vec4 f_color;   // final shaded fragment RGBA color

void main() {
    float edge = min(min(v_uv.x, 1.0 - v_uv.x), min(v_uv.y, 1.0 - v_uv.y));
    float border = 1.0 - smoothstep(0.0, 0.05, edge);
    vec3 rgb = mix(v_color.rgb, v_color.rgb * 0.65, border * 0.6);
    rgb = mix(rgb, min(rgb * 1.2 + 0.08, vec3(1.0)), v_hovered);
    f_color = vec4(rgb, v_color.a);
}

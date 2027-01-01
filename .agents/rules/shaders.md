---
trigger: glob
globs: "**/*.vert, **/*.frag, **/*.glsl"
---
- Target `#version 330 core`.
- Keep uniforms explicit and minimal; document input/output locations in 1 line each.
- Design shaders for procedural 2D shapes, signed distance fields (SDF), and additive glow—no external textures.
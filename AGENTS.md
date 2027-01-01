# AGENTS.md

## Stack & Environment
- OS: Ubuntu 26.04 (Linux). Run all commands with `uv run`; never use `pip` or edit `uv.lock` by hand.
- Deps: Python 3.x, `moderngl`, `pygame-ce`, `numpy`; dev: `pytest`, `pytest-bdd`, `ruff`. Do not add dependencies without asking.
- This repo is a **library** consumed by `map-editor` and private games (`mars`). Never add UI/editor dependencies (e.g., `imgui-bundle`).
- If OpenGL context fails on Wayland, set `os.environ["SDL_VIDEODRIVER"] = "x11"` before `pygame.init()`.

## Architecture Rules
- One subsystem per file; keep every file under 300 lines.
- Keep `src/game/` completely decoupled from `pygame`/`moderngl`.
- Preserve public API signatures (`Grid`, `Camera2D`, `map_io`, `TileRenderer`) and the `.npz` map format unless explicitly asked to change them.
- Batch rendering with `numpy` buffers and instanced draw calls—never loop `draw()` per object in Python.
- Put VFX (glow, particles, gradients, post-processing) in GLSL shaders under `shaders/`.

## Testing & Verification (BDD)
- Feature specs live in `tests/features/*.feature`. Never modify `.feature` files unless asked.
- Step definitions live in `tests/step_defs/test_*.py` using `pytest-bdd`.
- Mark GPU/window tests with `@pytest.mark.gpu`.
- Run before finishing: `uv run pytest -q -m "not gpu"`, `uv run ruff check .`, and `uv run ruff format --check .`.

## Token & Output Discipline
- Output code edits/diffs and brief bullet points only. No tutorials, intros, or wrap-up summaries.
- Edit only files directly needed for the current task; do not scan unrelated folders.
- For errors, inspect only the relevant file and line—do not re-read the whole codebase.
- Respect `.antigravityignore`; never inspect ignored directories via terminal commands.

## Docs
- Use NumPy docstring format for all implemented functions and methods.
- Keep the summary 1–2 lines focused on *what* it does, not *how* (no implementation details).
- Include `Parameters` and `Returns` only when types/names are not already self-explanatory.

## Changelog
- Every PR/merge request must add a concise bullet entry under `## [Unreleased]` in `CHANGELOG.md` (create the file if missing).
- Group entries under `Added`, `Changed`, or `Fixed` (Keep a Changelog format). Keep each line to 1 short sentence focused on what changed for consumers.
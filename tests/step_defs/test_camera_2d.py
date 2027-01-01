import numpy as np
import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from pytile_engine.core.camera import Camera2D

scenarios("../features/camera2d.feature")


@given(
    parsers.parse("a camera with viewport {width:d} by {height:d}"),
    target_fixture="camera",
)
def new_camera(width: int, height: int) -> Camera2D:
    return Camera2D(width, height)


@when(parsers.parse("I pan the camera by ({dx:g}, {dy:g})"))
def pan_camera(camera: Camera2D, dx: float, dy: float) -> None:
    camera.pan(dx, dy)


@when(parsers.parse("I zoom the camera by {factor:g}"))
def zoom_camera(camera: Camera2D, factor: float) -> None:
    camera.zoom_by(factor)


@then(parsers.parse("the camera position should be ({x:g}, {y:g})"))
def check_position(camera: Camera2D, x: float, y: float) -> None:
    assert camera.position == (pytest.approx(x), pytest.approx(y))


@then(parsers.parse("the camera zoom should be {zoom:g}"))
def check_zoom(camera: Camera2D, zoom: float) -> None:
    assert camera.zoom == pytest.approx(zoom)


@then(
    parsers.parse(
        "the view-projection matrix should be a numpy float32 array with shape {rows:d} by {cols:d}"
    )
)
def check_vp_matrix(camera: Camera2D, rows: int, cols: int) -> None:
    mat = camera.view_projection_matrix()
    assert isinstance(mat, np.ndarray)
    assert mat.dtype == np.float32
    assert mat.shape == (rows, cols)


@then(
    parsers.parse(
        "converting screen position ({sx:g}, {sy:g}) to world space should return ({wx:g}, {wy:g})"
    )
)
def check_screen_to_world(
    camera: Camera2D, sx: float, sy: float, wx: float, wy: float
) -> None:
    assert camera.screen_to_world(sx, sy) == (pytest.approx(wx), pytest.approx(wy))

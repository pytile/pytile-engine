Feature: 2D Orthographic Camera
  As a strategy game engine
  I want a 2D camera with pan, zoom, and coordinate conversion
  So that the renderer can project the map and the player can pick tiles with the mouse

  Scenario: Initializing the camera
    Given a camera with viewport 800 by 600
    Then the camera position should be (0, 0)
    And the camera zoom should be 1.0
    And the view-projection matrix should be a numpy float32 array with shape 4 by 4

  Scenario: Panning and zooming the camera
    Given a camera with viewport 800 by 600
    When I pan the camera by (5, -3)
    And I zoom the camera by 2.0
    Then the camera position should be (5, -3)
    And the camera zoom should be 2.0

  Scenario: Screen center maps to camera position in world space
    Given a camera with viewport 800 by 600
    When I pan the camera by (4, 3)
    Then converting screen position (400, 300) to world space should return (4.0, 3.0)
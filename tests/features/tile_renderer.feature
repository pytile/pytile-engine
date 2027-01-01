Feature: Instanced Tile Renderer Data
  As a 2D strategy game renderer
  I want to convert a Grid into flat float32 instance data
  So that ModernGL can draw the entire map in a single draw call

  Scenario: Building instance buffer data from a grid
    Given a grid with width 4 and height 3
    When I build the tile instance buffer
    Then the buffer should be a numpy float32 array
    And the buffer should contain 12 tile instances
    And each instance should have 6 floats (x, y, r, g, b, a)

  Scenario: Terrain colors are reflected in the instance buffer
    Given a grid with width 2 and height 2
    And the tile at (1, 0) is WATER
    When I build the tile instance buffer
    Then the tile instance at (1, 0) should have a distinct color from PLAINS
Feature: Map Serialization
  As a map designer
  I want to save and load Grid maps to disk
  So that large maps can be persisted and restored later

  Scenario: Saving and loading a grid preserves dimensions and terrain
    Given a grid with width 6 and height 4
    And the tile at (2, 1) is WATER
    When I save the grid to a map file and load it back
    Then the loaded grid should have width 6 and height 4
    And the loaded tile at (2, 1) should be WATER
    And all other tiles should match the original grid

  Scenario: Saving a map creates a file on disk
    Given a grid with width 10 and height 10
    When I save the grid to a map file
    Then the map file should exist
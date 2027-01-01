Feature: 2D Strategy Map Grid
  As a strategy game engine
  I want a 2D tile grid backed by a numpy array
  So that terrain can be queried, modified, and rendered efficiently

  Scenario: Initializing a default strategy map
    Given a new grid with width 10 and height 8
    Then the grid dimensions should be 10 by 8
    And the underlying tile storage should be a numpy array with shape 8 by 10
    And the tile at (0, 0) should be PLAINS

  Scenario: Checking map bounds
    Given a new grid with width 10 and height 8
    Then (0, 0) should be inside the map bounds
    And (9, 7) should be inside the map bounds
    And (10, 0) should be outside the map bounds
    And (0, 8) should be outside the map bounds
    And (-1, 3) should be outside the map bounds

  Scenario: Changing terrain and querying orthogonal neighbors
    Given a new grid with width 5 and height 5
    When I set the tile at (2, 2) to WATER
    Then the tile at (2, 2) should be WATER
    And the neighbors of (0, 0) should be (1, 0) and (0, 1)
    And the neighbors of (2, 2) should be (1, 2), (3, 2), (2, 1), and (2, 3)
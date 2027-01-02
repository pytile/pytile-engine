Feature: TileElement registration and instantiation
  As a game developer using pytile-engine
  I want to define custom TileElement subclasses with explicit IDs and visual/physical attributes
  So that the engine and editor can instantiate and look them up automatically

  Scenario: Defining a custom TileElement subclass registers it by ID
    Given a fresh TileElement registry
    When I define a TileElement subclass "Grass" with id 1 and display_name "Grass"
    Then the registry contains id 1 mapped to the "Grass" class

  Scenario: Instantiating a TileElement subclass with default attributes
    Given a fresh TileElement registry
    And a TileElement subclass "Grass" with id 1 and display_name "Grass"
    When I create a "Grass" instance at position (0, 0)
    Then the instance has the following attributes:
      | id           | 1       |
      | position     | (0, 0)  |
      | layer        | 0       |
      | texture      | None    |
      | solid        | (0,0,0) |
      | alpha        | 1.0     |
      | display_name | Grass   |

  Scenario: Instantiating a TileElement subclass with custom attributes
    Given a fresh TileElement registry
    And a TileElement subclass "Wall" with id 2 and attributes:
      | layer        | 1          |
      | texture      | wall_stone |
      | solid        | (255,0,0)  |
      | alpha        | 0.85       |
      | display_name | Stone Wall |
    When I create a "Wall" instance at position (4, 7)
    Then the instance has the following attributes:
      | id           | 2          |
      | position     | (4, 7)     |
      | layer        | 1          |
      | texture      | wall_stone |
      | solid        | (255,0,0)  |
      | alpha        | 0.85       |
      | display_name | Stone Wall |

  Scenario: Rejecting a subclass without an explicit ID
    Given a fresh TileElement registry
    When I attempt to define a TileElement subclass "BrokenTile" without an id
    Then a ValueError is raised mentioning "must define a class variable 'id'"

  Scenario: Rejecting a subclass with a duplicate ID
    Given a fresh TileElement registry
    And a TileElement subclass "Grass" with id 1 and display_name "Grass"
    When I attempt to define a TileElement subclass "Moss" with id 1
    Then a ValueError is raised mentioning "Duplicate id 1"
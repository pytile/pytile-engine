Feature: TextureManager caching and lookup
  As a game engine developer
  I want textures to be loaded once and referenced by string key
  So that multiple TileElement instances share the same GPU resource without duplication

  Scenario: TextureManager behaves as a singleton
    Given a fresh TextureManager with a mocked loader
    When I load texture "wall_stone" from path "assets/wall.png"
    And I create another TextureManager reference
    Then both references point to the exact same TextureManager instance
    And getting texture "wall_stone" from the second reference returns the cached texture

  Scenario: Loading a texture caches it under its key
    Given a fresh TextureManager with a mocked loader
    When I load texture "wall_stone" from path "assets/wall.png"
    Then the loader was called 1 time
    And getting texture "wall_stone" returns the cached texture

  Scenario: Loading the same texture key twice reuses the cached resource
    Given a fresh TextureManager with a mocked loader
    When I load texture "grass_top" from path "assets/grass.png"
    And I load texture "grass_top" from path "assets/grass.png"
    Then the loader was called 1 time
    And both calls return the exact same texture object

  Scenario: Getting an unknown texture key raises KeyError
    Given a fresh TextureManager with a mocked loader
    When I try to get texture "missing_tex"
    Then a KeyError is raised
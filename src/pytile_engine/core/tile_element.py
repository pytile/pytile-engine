"""Base class and registry for custom tile elements."""

from typing import Any, ClassVar

import moderngl


class TileElement:
    """Base class for auto-registered tile element definitions."""

    registry: ClassVar[dict[int, type[TileElement]]] = {}

    id: ClassVar[int]
    layer: int = 0
    texture: moderngl.Texture | None = None
    solid: tuple[int, int, int] = (0, 0, 0)
    alpha: float = 1.0
    display_name: str = ""

    def __init_subclass__(cls, **kwargs: Any) -> None:
        """Validate and register subclasses by their explicit ``id``."""
        super().__init_subclass__(**kwargs)
        if "id" not in cls.__dict__:
            raise ValueError(f"{cls.__name__} must define a class variable 'id'")
        if cls.id in TileElement.registry:
            existing = TileElement.registry[cls.id].__name__
            raise ValueError(
                f"Duplicate id {cls.id} for {cls.__name__} "
                f"(already registered to {existing})"
            )
        TileElement.registry[cls.id] = cls

    def __init__(self, position: tuple[int, int] = (0, 0)) -> None:
        """Initialize a tile element instance at the given position."""
        self.position = position

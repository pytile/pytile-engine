"""ModernGL texture caching and lookup manager for the renderer."""

from collections.abc import Callable
from pathlib import Path
from typing import Any, ClassVar

import moderngl


class TextureManager:
    """Cache ModernGL textures by string key as a singleton."""

    _instance: ClassVar[TextureManager | None] = None
    _initialized: bool

    def __new__(cls, *args: Any, **kwargs: Any) -> TextureManager:
        """Return the shared TextureManager instance, creating it if needed."""
        if cls._instance is None:
            instance = super().__new__(cls)
            instance._initialized = False
            cls._instance = instance
        return cls._instance

    def __init__(
        self,
        ctx: moderngl.Context | None = None,
        loader: Callable[[str], moderngl.Texture] | None = None,
    ) -> None:
        """Initialize the singleton with a ModernGL context and optional loader.

        Parameters
        ----------
        ctx
            Active ModernGL rendering context.
        loader
            Optional callable accepting a path string and returning a
            ``moderngl.Texture``.
        """
        if self._initialized:
            return
        self.ctx = ctx
        self._loader = loader
        self._textures: dict[str, moderngl.Texture] = {}
        self._initialized = True

    def load(self, key: str, path: str | Path) -> moderngl.Texture:
        """Load and cache a texture under the given key if not already loaded.

        Parameters
        ----------
        key
            Unique string identifier for the texture.
        path
            File path passed to the loader when the key is not yet cached.

        Returns
        -------
        moderngl.Texture
            The cached or newly loaded ModernGL texture.

        Raises
        ------
        RuntimeError
            If the key is not cached and no texture loader was provided.
        """
        if key not in self._textures:
            if self._loader is None:
                raise RuntimeError("No texture loader configured on TextureManager")
            self._textures[key] = self._loader(str(path))
        return self._textures[key]

    def get(self, key: str) -> moderngl.Texture:
        """Return the cached texture associated with the given key.

        Parameters
        ----------
        key
            Unique string identifier for the texture.

        Returns
        -------
        moderngl.Texture
            The cached ModernGL texture.

        Raises
        ------
        KeyError
            If no texture is cached under ``key``.
        """
        return self._textures[key]

    def release(self) -> None:
        """Release all cached ModernGL textures and clear the cache."""
        for texture in self._textures.values():
            texture.release()
        self._textures.clear()

"""load and cache png textures from Assets/.

textures need an open window. unload before close_window.
"""

from pathlib import Path

from pyray import (
    Texture,
    is_texture_valid,
    load_texture,
    unload_texture,
)

ASSETS_DIR = Path(__file__).resolve().parent.parent / "Assets"
STONES_PNG = "stones.png"
STONE_TILE = 32

_textures: dict[str, Texture] = {}


def asset_path(name: str) -> Path:
    """path to a file inside Assets/. rejects path tricks"""
    path = (ASSETS_DIR / name).resolve()
    if path.parent != ASSETS_DIR.resolve():
        raise ValueError(f"asset name must be a file in Assets/: {name}")
    return path


def load_image(name: str) -> Texture:
    """return a cached texture. loads from disk on first use"""
    cached = _textures.get(name)
    if cached is not None:
        return cached

    path = asset_path(name)
    if not path.is_file():
        raise FileNotFoundError(f"missing asset: {path}")

    texture = load_texture(str(path))
    if not is_texture_valid(texture):
        raise RuntimeError(f"failed to load texture: {path}")

    _textures[name] = texture
    return texture


def preload_images() -> None:
    """load known textures into the cache"""
    load_image(STONES_PNG)


def unload_assets() -> None:
    """free cached textures"""
    for texture in _textures.values():
        unload_texture(texture)
    _textures.clear()


def _self_check() -> None:
    sheet = asset_path(STONES_PNG)
    assert sheet.is_file()

    try:
        asset_path("../main.py")
    except ValueError:
        pass
    else:
        raise AssertionError("path escape should fail")

    try:
        asset_path("missing.png")
        load_image("missing.png")
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("missing asset should fail")


if __name__ == "__main__":
    _self_check()
    print("assets self-check ok")

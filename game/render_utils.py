"""shared draw helpers"""

from pyray import (
    BLACK,
    WHITE,
    Texture,
    draw_rectangle,
    draw_text,
    draw_texture_pro,
    fade,
    get_screen_height,
    get_screen_width,
    gui_button,
    gui_window_box,
    measure_text,
)

MODAL_WIDTH = 680
MODAL_HEIGHT = 460
MODAL_PAD = 16
MODAL_TITLE_BAR = 24


def center_x(width: float) -> float:
    return (get_screen_width() - width) / 2


def draw_centered_label(text: str, y: int, size: int) -> None:
    x = (get_screen_width() - measure_text(text, size)) // 2
    draw_text(text, x, y, size, BLACK)


def centered_button(
    label: str,
    y: float,
    width: float,
    height: float,
) -> bool:
    bounds = (center_x(width), y, width, height)
    return bool(gui_button(bounds, label))

def button(
    label: str,
    x: float,
    y: float,
    width: float,
    height: float,
    ) -> bool:
    bounds = (x, y, width, height)
    return bool(gui_button(bounds, label))

def draw_modal(
    title: str,
    width: float = MODAL_WIDTH,
    height: float = MODAL_HEIGHT,
) -> tuple[bool, float, float, float, float]:
    """draw centered modal chrome.

    return (closed, x, y, width, height)
    """
    screen_w = get_screen_width()
    screen_h = get_screen_height()
    draw_rectangle(0, 0, screen_w, screen_h, fade(BLACK, 0.4))

    x = (screen_w - width) / 2
    y = (screen_h - height) / 2
    closed = bool(gui_window_box((x, y, width, height), title))
    return closed, x, y, width, height


def modal_content_pos(x: float, y: float) -> tuple[int, int]:
    """top-left of modal body under the title bar"""
    return int(x) + MODAL_PAD, int(y) + MODAL_TITLE_BAR + MODAL_PAD


def draw_tile(
    texture: Texture,
    col: int,
    row: int,
    tile: int,
    x: float,
    y: float,
    scale: float = 1.0,
) -> None:
    """draw one atlas cell. col/row are tile indexes, not pixels"""
    src = (col * tile, row * tile, tile, tile)
    dst = (x, y, tile * scale, tile * scale)
    draw_texture_pro(texture, src, dst, (0, 0), 0.0, WHITE)

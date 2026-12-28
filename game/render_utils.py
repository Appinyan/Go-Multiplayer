"""shared draw helpers"""

from pyray import (
    BLACK,
    draw_rectangle,
    fade,
    get_screen_height,
    get_screen_width,
    gui_window_box,
)

MODAL_WIDTH = 680
MODAL_HEIGHT = 460
MODAL_PAD = 16
MODAL_TITLE_BAR = 24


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

"""shared draw helpers"""

from pyray import (
    BLACK,
    draw_rectangle,
    draw_text,
    fade,
    get_screen_height,
    get_screen_width,
    gui_window_box,
)

MODAL_WIDTH = 680
MODAL_HEIGHT = 460
MODAL_PAD = 16
MODAL_TITLE_BAR = 24
MODAL_TEXT_SIZE = 20


def draw_modal(
    title: str,
    body: str,
    width: float = MODAL_WIDTH,
    height: float = MODAL_HEIGHT,
) -> bool:
    """draw centered modal. return True when closed"""
    screen_w = get_screen_width()
    screen_h = get_screen_height()
    draw_rectangle(0, 0, screen_w, screen_h, fade(BLACK, 0.4))

    x = (screen_w - width) / 2
    y = (screen_h - height) / 2
    if gui_window_box((x, y, width, height), title):
        return True

    draw_text(
        body,
        int(x) + MODAL_PAD,
        int(y) + MODAL_TITLE_BAR + MODAL_PAD,
        MODAL_TEXT_SIZE,
        BLACK,
    )
    return False

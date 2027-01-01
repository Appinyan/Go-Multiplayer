"""shared draw helpers"""

from pyray import (
    BEIGE,
    BLACK,
    WHITE,
    Texture,
    draw_line,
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


def board_layout(size: int) -> tuple[float, float, float]:
    """return (left, top, step) for a size x size intersection grid"""
    screen_w = get_screen_width()
    screen_h = get_screen_height()
    top = 56
    bottom = 100
    side = min(screen_w - 80, screen_h - top - bottom)
    x = (screen_w - side) / 2
    y = float(top)
    pad = side * 0.06
    grid = side - 2 * pad
    step = grid / (size - 1)
    return x + pad, y + pad, step


def draw_board(size: int) -> None:
    """crude board: filled square plus a size x size line grid.

    STUB: replace with real board art later.
    """
    if size < 2:
        return

    screen_w = get_screen_width()
    screen_h = get_screen_height()
    top = 56
    bottom = 100
    side = min(screen_w - 80, screen_h - top - bottom)
    x = (screen_w - side) / 2
    y = float(top)
    draw_rectangle(int(x), int(y), int(side), int(side), BEIGE)

    left, top_line, step = board_layout(size)
    right = left + step * (size - 1)
    bottom_line = top_line + step * (size - 1)
    for i in range(size):
        px = left + i * step
        py = top_line + i * step
        draw_line(int(left), int(py), int(right), int(py), BLACK)
        draw_line(int(px), int(top_line), int(px), int(bottom_line), BLACK)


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

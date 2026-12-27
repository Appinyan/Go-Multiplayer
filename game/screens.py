"""
menu screen stubs drawn with raygui
"""

from enum import Enum, auto

from pyray import (
    BLACK,
    draw_text,
    ffi,
    get_screen_height,
    get_screen_width,
    gui_button,
    gui_slider,
    measure_text,
)

from game.render_utils import draw_modal

# shared layout
# TODO: needs to be extracted from here to a formal config system
TITLE_SIZE = 64
LABEL_SIZE = 28
BUTTON_WIDTH = 240
BUTTON_HEIGHT = 44
SETTINGS_BUTTON_WIDTH = 160
BUTTON_GAP = 16
SLIDER_WIDTH = 280
SLIDER_HEIGHT = 20
BACK_WIDTH = 120
BACK_HEIGHT = 36

# STUB: write the rules of go here.
RULES_TEXT = "Rules go here."


class Screen(Enum):
    HOME = auto()
    PLAY = auto()
    SETTINGS = auto()


class HomeState:
    """home screen ui state"""

    def __init__(self) -> None:
        self.rules_open = False


class SettingsState:
    """
    slider values for the settings screen

    values in cffi float pointers because raygui writes through them
    """

    def __init__(self) -> None:
        # STUB: load saved volumes from disk / user config.
        self.music = ffi.new("float *", 0.8)
        self.sfx = ffi.new("float *", 0.8)


def _center_x(width: float) -> float:
    return (get_screen_width() - width) / 2


def _draw_centered_label(text: str, y: int, size: int) -> None:
    x = (get_screen_width() - measure_text(text, size)) // 2
    draw_text(text, x, y, size, BLACK)


def _button(
    label: str,
    y: float,
    width: float,
    height: float = BUTTON_HEIGHT,
) -> bool:
    bounds = (_center_x(width), y, width, height)
    return bool(gui_button(bounds, label))


def draw_home(state: HomeState) -> Screen | None:
    """title screen: singleplayer, multiplayer, settings, rules"""
    if state.rules_open:
        if draw_modal("Rules", RULES_TEXT):
            state.rules_open = False
        return None

    _draw_centered_label("GO!!!", 88, TITLE_SIZE)

    first_y = get_screen_height() * 0.36
    if _button("Singleplayer", first_y, BUTTON_WIDTH):
        # STUB: start a local game instead of the WIP placeholder.
        return Screen.PLAY
    second_y = first_y + BUTTON_HEIGHT + BUTTON_GAP
    if _button("Multiplayer", second_y, BUTTON_WIDTH):
        # STUB: open lobby / matchmaking instead of the WIP placeholder.
        return Screen.PLAY
    third_y = second_y + BUTTON_HEIGHT + BUTTON_GAP
    if _button("Settings", third_y, SETTINGS_BUTTON_WIDTH):
        return Screen.SETTINGS
    fourth_y = third_y + BUTTON_HEIGHT + BUTTON_GAP
    if _button("Rules", fourth_y, SETTINGS_BUTTON_WIDTH):
        state.rules_open = True
    return None


def draw_play() -> Screen | None:
    """placeholder"""
    # STUB: obvious, game
    _draw_centered_label("game wip", 240, LABEL_SIZE)
    back_y = get_screen_height() - 80
    if _button("Back", back_y, BACK_WIDTH, BACK_HEIGHT):
        return Screen.HOME
    return None


def draw_settings(state: SettingsState) -> Screen | None:
    """sliders stub"""
    _draw_centered_label("Settings", 88, LABEL_SIZE)

    slider_x = _center_x(SLIDER_WIDTH)
    music_y = 220
    sfx_y = 270
    # STUB: apply music volume to the audio device on change.
    gui_slider(
        (slider_x, music_y, SLIDER_WIDTH, SLIDER_HEIGHT),
        "Music",
        f"{int(state.music[0] * 100)}",
        state.music,
        0.0,
        1.0,
    )
    # STUB: apply sfx volume to the audio device on change.
    gui_slider(
        (slider_x, sfx_y, SLIDER_WIDTH, SLIDER_HEIGHT),
        "Sfx",
        f"{int(state.sfx[0] * 100)}",
        state.sfx,
        0.0,
        1.0,
    )

    back_y = get_screen_height() - 80
    if _button("Back", back_y, BACK_WIDTH, BACK_HEIGHT):
        return Screen.HOME
    return None

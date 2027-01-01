"""
menu screen stubs drawn with raygui
"""

from enum import Enum, auto

from pyray import (
    BLACK,
    draw_text,
    get_screen_height,
    gui_lock,
    gui_slider,
    gui_unlock,
)

from game.assets import STONE_TILE, STONES_PNG, load_image
from game.render_utils import (
    centered_button,
    button,
    center_x,
    draw_centered_label,
    draw_modal,
    draw_tile,
    modal_content_pos,
)
from game.settings import SettingsState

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
    SELECT = auto()
    PLAY = auto()


class HomeState:
    """home screen ui state"""

    def __init__(self) -> None:
        self.rules_open = False
        self.settings_open = False

class SelectState:
    """home screen ui state"""

    def __init__(self) -> None:
        self.selected_color: str | None = None

def _draw_rules_modal() -> bool:
    closed, x, y, _w, _h = draw_modal("Rules")
    if closed:
        return True
    text_x, text_y = modal_content_pos(x, y)
    draw_text(RULES_TEXT, text_x, text_y, 20, BLACK)
    return False


def _draw_settings_modal(state: SettingsState) -> bool:
    closed, x, y, width, _h = draw_modal(
        "Settings",
        width=420,
        height=220,
    )
    if closed:
        return True

    slider_x = x + (width - SLIDER_WIDTH) / 2
    music_y = y + 64
    sfx_y = y + 114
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
    return False


def draw_home(state: HomeState, settings: SettingsState) -> Screen | None:
    """title screen: singleplayer, multiplayer, settings, rules"""
    modal_was_open = state.rules_open or state.settings_open
    if modal_was_open:
        gui_lock()

    draw_centered_label("GO!!!", 88, TITLE_SIZE)

    next_screen: Screen | None = None
    first_y = get_screen_height() * 0.36
    if centered_button("Singleplayer", first_y, BUTTON_WIDTH, BUTTON_HEIGHT):
        # STUB: start a local game instead of the WIP placeholder.
        next_screen = Screen.SELECT
    second_y = first_y + BUTTON_HEIGHT + BUTTON_GAP
    if centered_button("Multiplayer", second_y, BUTTON_WIDTH, BUTTON_HEIGHT):
        # STUB: open lobby / matchmaking instead of the WIP placeholder.
        next_screen = Screen.PLAY
    third_y = second_y + BUTTON_HEIGHT + BUTTON_GAP
    if centered_button("Settings", third_y, SETTINGS_BUTTON_WIDTH, BUTTON_HEIGHT):
        state.settings_open = True
    fourth_y = third_y + BUTTON_HEIGHT + BUTTON_GAP
    if centered_button("Rules", fourth_y, SETTINGS_BUTTON_WIDTH, BUTTON_HEIGHT):
        state.rules_open = True

    if modal_was_open:
        gui_unlock()

    if state.rules_open:
        if _draw_rules_modal():
            state.rules_open = False
        return None
    if state.settings_open:
        if _draw_settings_modal(settings):
            settings.save()
            state.settings_open = False
        return None
    return next_screen


def _draw_stone_tiles() -> None:
    """test draw: black and white tiles from stones.png"""
    sheet = load_image(STONES_PNG)
    scale = 2.0
    size = STONE_TILE * scale
    gap = 24.0
    x = center_x(size * 2 + gap)
    y = 160.0
    draw_tile(sheet, 0, 0, STONE_TILE, x, y, scale)
    draw_tile(sheet, 1, 0, STONE_TILE, x + size + gap, y, scale)


def draw_select(state: SelectState) -> Screen | None:
    """placeholder"""
    # STUB: obvious, game
    draw_centered_label("Select Color", 48, LABEL_SIZE)
    next_screen: Screen | None = None
    colors_y = get_screen_height() * 0.36
    total_width = BUTTON_WIDTH * 2 + BUTTON_GAP
    start_x = center_x(total_width)
    if button("Black", start_x, colors_y, BUTTON_WIDTH, BUTTON_HEIGHT):
        state.selected_color = "black"
        next_screen = Screen.PLAY
    if button("White", start_x + BUTTON_WIDTH + BUTTON_GAP, colors_y, BUTTON_WIDTH, BUTTON_HEIGHT):
        state.selected_color = "white"
        next_screen = Screen.PLAY
    back_y = get_screen_height() - 80
    if centered_button("Back", back_y, BACK_WIDTH, BACK_HEIGHT):
        return Screen.HOME
    return next_screen
    
def draw_play() -> Screen | None:
    """placeholder"""
    # STUB: obvious, game
    draw_centered_label("wip", 48, LABEL_SIZE)
    _draw_stone_tiles()
    back_y = get_screen_height() - 80
    if centered_button("Back", back_y, BACK_WIDTH, BACK_HEIGHT):
        return Screen.HOME
    return None

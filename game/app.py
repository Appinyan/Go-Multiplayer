"""Window loop and screen routing."""

from pyray import (
    WHITE,
    GuiControl,
    GuiDefaultProperty,
    begin_drawing,
    clear_background,
    close_window,
    end_drawing,
    gui_set_style,
    init_window,
    set_target_fps,
    window_should_close,
)

from game.assets import preload_images, unload_assets
from game.screens import (
    HomeState,
    PlayState,
    Screen,
    SelectState,
    draw_home,
    draw_play,
    draw_select,
)
from game.settings import SettingsState

WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
WINDOW_TITLE = "go"
TARGET_FPS = 60
GUI_TEXT_SIZE = 20


def _apply_gui_style() -> None:
    gui_set_style(
        GuiControl.DEFAULT,
        GuiDefaultProperty.TEXT_SIZE,
        GUI_TEXT_SIZE,
    )


def run() -> None:
    init_window(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
    set_target_fps(TARGET_FPS)
    _apply_gui_style()
    preload_images()

    screen = Screen.HOME
    home = HomeState()
    play = PlayState()
    settings = SettingsState()
    select = SelectState()

    while not window_should_close():
        begin_drawing()
        clear_background(WHITE)

        next_screen: Screen | None = None
        if screen is Screen.HOME:
            next_screen = draw_home(home, settings)
        elif screen is Screen.SELECT:
            next_screen = draw_select(select)
        elif screen is Screen.PLAY:
            next_screen = draw_play(play)

        if next_screen is not None:
            if next_screen is Screen.PLAY:
                play.reset()
            screen = next_screen

        end_drawing()

    settings.save()
    unload_assets()
    close_window()

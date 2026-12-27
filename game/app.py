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

from game.screens import (
    HomeState,
    Screen,
    SettingsState,
    draw_home,
    draw_play,
    draw_settings,
)

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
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

    screen = Screen.HOME
    home = HomeState()
    settings = SettingsState()

    while not window_should_close():
        begin_drawing()
        clear_background(WHITE)

        next_screen: Screen | None = None
        if screen is Screen.HOME:
            next_screen = draw_home(home)
        elif screen is Screen.PLAY:
            next_screen = draw_play()
        elif screen is Screen.SETTINGS:
            next_screen = draw_settings(settings)

        if next_screen is not None:
            screen = next_screen

        end_drawing()

    close_window()

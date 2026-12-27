from pyray import (
    WHITE,
    begin_drawing,
    clear_background,
    close_window,
    end_drawing,
    init_window,
    set_target_fps,
    window_should_close,
)

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
WINDOW_TITLE = "go"


def main() -> None:
    init_window(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
    set_target_fps(60)

    while not window_should_close():
        begin_drawing()
        clear_background(WHITE)
        end_drawing()

    close_window()


if __name__ == "__main__":
    main()

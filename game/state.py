"""local go rules. no drawing, no input."""

EMPTY = 0
BLACK = 1
WHITE = 2


def _opponent(color: int) -> int:
    return WHITE if color == BLACK else BLACK


class GameState:
    """one local game on a size x size board"""

    def __init__(self, size: int) -> None:
        if size < 2:
            raise ValueError("board size must be at least 2")
        self.size = size
        self.grid = [[EMPTY] * size for _ in range(size)]
        self.to_move = BLACK
        self.ko: tuple[int, int] | None = None
        self.black_caps = 0
        self.white_caps = 0
        self.passes = 0
        self.over = False

    def play(self, x: int, y: int) -> bool:
        """place the current color at (x, y). false if illegal"""
        if self.over or not self._on_board(x, y):
            return False
        if self.grid[y][x] != EMPTY:
            return False
        if self.ko == (x, y):
            return False

        color = self.to_move
        opp = _opponent(color)
        self.grid[y][x] = color

        captured: list[tuple[int, int]] = []
        seen: set[tuple[int, int]] = set()
        for nx, ny in self._neighbors(x, y):
            if self.grid[ny][nx] != opp or (nx, ny) in seen:
                continue
            group = self._group(nx, ny)
            seen.update(group)
            if not self._liberties(group):
                captured.extend(group)

        for cx, cy in captured:
            self.grid[cy][cx] = EMPTY

        own = self._group(x, y)
        if not self._liberties(own):
            self.grid[y][x] = EMPTY
            for cx, cy in captured:
                self.grid[cy][cx] = opp
            return False

        if color == BLACK:
            self.black_caps += len(captured)
        else:
            self.white_caps += len(captured)

        if len(captured) == 1 and len(self._liberties(own)) == 1:
            self.ko = captured[0]
        else:
            self.ko = None

        self.to_move = opp
        self.passes = 0
        return True

    def pass_turn(self) -> None:
        if self.over:
            return
        self.to_move = _opponent(self.to_move)
        self.ko = None
        self.passes += 1
        if self.passes >= 2:
            self.over = True

    def _on_board(self, x: int, y: int) -> bool:
        return 0 <= x < self.size and 0 <= y < self.size

    def _neighbors(self, x: int, y: int) -> list[tuple[int, int]]:
        out: list[tuple[int, int]] = []
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if self._on_board(nx, ny):
                out.append((nx, ny))
        return out

    def _group(self, x: int, y: int) -> list[tuple[int, int]]:
        color = self.grid[y][x]
        stack = [(x, y)]
        seen = {(x, y)}
        while stack:
            cx, cy = stack.pop()
            for nx, ny in self._neighbors(cx, cy):
                if (nx, ny) in seen or self.grid[ny][nx] != color:
                    continue
                seen.add((nx, ny))
                stack.append((nx, ny))
        return list(seen)

    def _liberties(self, group: list[tuple[int, int]]) -> set[tuple[int, int]]:
        libs: set[tuple[int, int]] = set()
        for x, y in group:
            for nx, ny in self._neighbors(x, y):
                if self.grid[ny][nx] == EMPTY:
                    libs.add((nx, ny))
        return libs


def _self_check() -> None:
    game = GameState(9)
    assert game.play(1, 1)
    assert game.grid[1][1] == BLACK
    assert not game.play(1, 1)

    # surround and capture a white stone
    game = GameState(9)
    assert game.play(1, 0)  # B
    assert game.play(1, 1)  # W
    assert game.play(0, 1)  # B
    assert game.play(8, 8)  # W dummy
    assert game.play(2, 1)  # B
    assert game.play(8, 7)  # W dummy
    assert game.play(1, 2)  # B captures
    assert game.grid[1][1] == EMPTY
    assert game.black_caps == 1

    # suicide is illegal
    game = GameState(9)
    assert game.play(0, 1)  # B
    assert game.play(8, 8)  # W dummy
    assert game.play(1, 0)  # B
    assert not game.play(0, 0)  # W suicide
    assert game.grid[0][0] == EMPTY
    assert game.to_move == WHITE

    # simple ko: black cannot recapture at once
    game = GameState(5)
    setup = [
        (1, 0),  # B
        (2, 0),  # W
        (0, 1),  # B
        (3, 1),  # W
        (1, 2),  # B
        (2, 2),  # W
        (2, 1),  # B
        (1, 1),  # W captures B at (2, 1)
    ]
    for x, y in setup:
        assert game.play(x, y), (x, y)
    assert game.grid[1][2] == EMPTY
    assert game.ko == (2, 1)
    assert game.to_move == BLACK
    assert not game.play(2, 1)
    assert game.play(4, 4)  # B elsewhere clears ko
    assert game.ko is None
    assert game.play(2, 1)  # W may fill later

    game.pass_turn()
    game.pass_turn()
    assert game.over


if __name__ == "__main__":
    _self_check()
    print("state self-check ok")

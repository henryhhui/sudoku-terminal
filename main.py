"""A terminal-based Sudoku game."""

import curses
import argparse
import random
import time


BOARD_SIZE = 9
BOX_SIZE = 3
BOARD_WIDTH = 37
MIN_TERMINAL_HEIGHT = 28
MIN_TERMINAL_WIDTH = 62
FOOTER_WIDTH = 40

DIFFICULTIES = {
    "1": ("Easy", 25),
    "2": ("Medium", 35),
    "3": ("Hard", 45),
}


def safe_addstr(
    screen: curses.window,
    row: int,
    column: int,
    text: str,
    attribute: int = curses.A_NORMAL,
) -> None:
    """Write text only when it fits the current terminal bounds."""
    height, width = screen.getmaxyx()
    if row < 0 or column < 0 or row >= height or column >= width:
        return

    visible_text = text[: max(0, width - column)]
    if visible_text:
        try:
            screen.addstr(row, column, visible_text, attribute)
        except curses.error:
            return


def draw_colored_segments(
    screen: curses.window,
    row: int,
    column: int,
    segments: tuple[tuple[str, int], ...],
) -> None:
    """Draw colored text segments at exact absolute columns."""
    cursor = column
    for text, attribute in segments:
        safe_addstr(screen, row, cursor, text, attribute)
        cursor += len(text)


def is_valid_placement(
    board: list[list[int | str]],
    row: int,
    col: int,
    num: int,
) -> bool:
    """Return whether a number can be placed in the requested cell."""
    if (
        not 0 <= row < BOARD_SIZE
        or not 0 <= col < BOARD_SIZE
        or not 1 <= num <= 9
    ):
        return False

    if any(
        value == num
        for column, value in enumerate(board[row])
        if column != col
    ):
        return False

    if any(
        board[row_index][col] == num
        for row_index in range(BOARD_SIZE)
        if row_index != row
    ):
        return False

    start_row = BOX_SIZE * (row // BOX_SIZE)
    start_col = BOX_SIZE * (col // BOX_SIZE)
    for row_index in range(start_row, start_row + BOX_SIZE):
        for col_index in range(start_col, start_col + BOX_SIZE):
            if (row_index != row or col_index != col) and board[row_index][col_index] == num:
                return False

    return True


def generate_sudoku_board(difficulty: int) -> list[list[int | str]]:
    """Generate a playable puzzle and retain an exact known solution."""
    puzzle, _ = generate_sudoku_puzzle(difficulty)
    return puzzle


def generate_sudoku_puzzle(
    difficulty: int,
) -> tuple[list[list[int | str]], list[list[int]]]:
    """Generate a valid Sudoku puzzle and return its solution."""
    if str(difficulty) not in DIFFICULTIES:
        raise ValueError("Difficulty must be 1, 2, or 3.")

    board: list[list[int | str]] = [
        [0 for _ in range(BOARD_SIZE)]
        for _ in range(BOARD_SIZE)
    ]

    def solve(current_board: list[list[int | str]]) -> bool:
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                if current_board[row][col] == 0:
                    for num in random.sample(range(1, 10), 9):
                        if is_valid_placement(current_board, row, col, num):
                            current_board[row][col] = num
                            if solve(current_board):
                                return True
                            current_board[row][col] = 0
                    return False
        return True

    solve(board)

    solution = [
        [int(value) for value in row]
        for row in board
    ]
    puzzle = [row.copy() for row in board]
    cells = [
        (row, col)
        for row in range(BOARD_SIZE)
        for col in range(BOARD_SIZE)
    ]
    random.shuffle(cells)

    for row, col in cells:
        if sum(value == "_" for puzzle_row in puzzle for value in puzzle_row) >= DIFFICULTIES[str(difficulty)][1]:
            break

        previous = puzzle[row][col]
        puzzle[row][col] = "_"
        if count_solutions(puzzle) != 1:
            puzzle[row][col] = previous

    return puzzle, solution


def count_solutions(board: list[list[int | str]], limit: int = 2) -> int:
    """Count solutions for a puzzle, stopping once limit is reached."""
    working = [row.copy() for row in board]
    found = 0

    def solve() -> None:
        nonlocal found
        if found >= limit:
            return

        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                if working[row][col] == "_":
                    for num in range(1, 10):
                        if is_valid_placement(working, row, col, num):
                            working[row][col] = num
                            solve()
                            working[row][col] = "_"
                            if found >= limit:
                                return
                    return

        found += 1

    solve()
    return found


def format_elapsed_time(elapsed_seconds: float) -> str:
    """Format elapsed seconds as MM:SS."""
    minutes = int(elapsed_seconds // 60)
    seconds = int(elapsed_seconds % 60)
    return f"{minutes:02d}:{seconds:02d}"


def make_horizontal_border(kind: str = "normal") -> str:
    """Build a continuous Sudoku border line at the grid's 37-character width."""
    if kind == "top":
        return "╔═══╤═══╤═══╦═══╤═══╤═══╦═══╤═══╤═══╗"
    if kind == "middle":
        return "╠═══╪═══╪═══╬═══╪═══╪═══╬═══╪═══╪═══╣"
    if kind == "bottom":
        return "╚═══╧═══╧═══╩═══╧═══╧═══╩═══╧═══╧═══╝"
    return "╟───┼───┼───╫───┼───┼───╫───┼───┼───╢"


def is_board_complete(
    board: list[list[int | str]],
    solution: list[list[int]] | None = None,
) -> bool:
    """Return whether the board is filled and matches the known solution."""
    if any(value == "_" for row in board for value in row):
        return False

    if solution is not None:
        return all(
            board[row][col] == solution[row][col]
            for row in range(BOARD_SIZE)
            for col in range(BOARD_SIZE)
        )

    for row in board:
        if set(row) != set(range(1, 10)):
            return False

    for col in range(BOARD_SIZE):
        values = [board[row][col] for row in range(BOARD_SIZE)]
        if set(values) != set(range(1, 10)):
            return False

    for start_row in range(0, BOARD_SIZE, BOX_SIZE):
        for start_col in range(0, BOARD_SIZE, BOX_SIZE):
            values = [
                board[row][col]
                for row in range(start_row, start_row + 3)
                for col in range(start_col, start_col + 3)
            ]
            if set(values) != set(range(1, 10)):
                return False

    return True


def is_in_selected_section(
    row: int,
    col: int,
    selected_row: int,
    selected_col: int,
) -> tuple[bool, bool, bool]:
    """Return whether a cell shares the row, column, or 3x3 box."""
    same_row = row == selected_row
    same_col = col == selected_col
    same_box = (
        row // 3 == selected_row // 3
        and col // 3 == selected_col // 3
    )
    return same_row, same_col, same_box


def init_curses(screen: curses.window) -> None:
    """Configure the curses terminal interface."""
    curses.curs_set(0)
    screen.nodelay(True)
    screen.keypad(True)
    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(1, curses.COLOR_CYAN, -1)      # Structure and section
    curses.init_pair(2, curses.COLOR_GREEN, -1)     # Entered values and success
    curses.init_pair(3, curses.COLOR_WHITE, -1)     # Neutral text
    curses.init_pair(4, curses.COLOR_RED, -1)       # Quit and errors
    curses.init_pair(5, curses.COLOR_BLACK, curses.COLOR_YELLOW)  # Cursor
    curses.init_pair(6, curses.COLOR_WHITE, -1)     # Fixed values
    curses.init_pair(7, curses.COLOR_BLUE, -1)      # Grid context and empty cells
    curses.init_pair(8, curses.COLOR_BLUE, -1)      # Row and navigation
    curses.init_pair(9, curses.COLOR_MAGENTA, -1)   # Matching values
    curses.init_pair(10, curses.COLOR_CYAN, -1)     # Section and clear
    curses.init_pair(11, curses.COLOR_BLACK, curses.COLOR_CYAN)
    curses.init_pair(12, curses.COLOR_BLUE, -1)     # Medium difficulty
    curses.init_pair(13, curses.COLOR_GREEN, -1)    # Success status
    curses.init_pair(14, curses.COLOR_RED, -1)      # Error status


def choose_difficulty(screen: curses.window) -> int:
    """Display a selectable difficulty menu."""
    init_curses(screen)
    selected = 1

    while True:
        screen.erase()
        height, width = screen.getmaxyx()
        if height < MIN_TERMINAL_HEIGHT or width < MIN_TERMINAL_WIDTH:
            safe_addstr(
                screen,
                0,
                0,
                f"Please enlarge the terminal to at least "
                f"{MIN_TERMINAL_WIDTH} x {MIN_TERMINAL_HEIGHT}.",
            )
            screen.refresh()
            time.sleep(0.05)
            continue

        safe_addstr(
            screen,
            1,
            2,
            "SUDOKU TERMINAL",
            curses.color_pair(1) | curses.A_BOLD,
        )
        safe_addstr(screen, 3, 2, "SELECT DIFFICULTY", curses.A_BOLD)

        for key, (name, _) in ((1, ("Easy", 25)), (2, ("Medium", 35)), (3, ("Hard", 45))):
            prefix = ">" if key == selected else " "
            if key == selected:
                attribute = curses.color_pair(11) | curses.A_BOLD
            elif key == 1:
                attribute = curses.color_pair(2)
            elif key == 2:
                attribute = curses.color_pair(12)
            else:
                attribute = curses.color_pair(4)
            name_text = name.upper()
            safe_addstr(
                screen,
                5 + key,
                4,
                prefix + "  " + str(key) + "   " + name_text
                + (" " * max(0, 8 - len(name_text))),
                attribute,
            )

        draw_colored_segments(
            screen,
            10,
            2,
            (
                ("↑/↓ ", curses.color_pair(8) | curses.A_BOLD),
                ("SELECT", curses.color_pair(3)),
                ("    ", curses.color_pair(3)),
                ("ENTER", curses.color_pair(11) | curses.A_BOLD),
                (" ", curses.color_pair(3)),
                ("CONFIRM", curses.color_pair(3)),
                ("    ", curses.color_pair(3)),
                ("Q ", curses.color_pair(4) | curses.A_BOLD),
                ("QUIT", curses.color_pair(3)),
            ),
        )
        screen.refresh()

        key = screen.getch()
        if key == curses.KEY_UP:
            selected = max(1, selected - 1)
        elif key == curses.KEY_DOWN:
            selected = min(3, selected + 1)
        elif key in (10, 13, ord(" ")) and 1 <= selected <= 3:
            return selected
        elif key in (ord("q"), ord("Q")):
            return 0

        time.sleep(0.05)


def draw_curses_board(
    screen: curses.window,
    board: list[list[int | str]],
    puzzle: list[list[int | str]],
    elapsed_seconds: float,
    selected_row: int,
    selected_col: int,
    status: str,
) -> None:
    """Draw the game with a fixed-width grid and live timer."""
    screen.erase()
    height, width = screen.getmaxyx()

    if height < MIN_TERMINAL_HEIGHT or width < MIN_TERMINAL_WIDTH:
        safe_addstr(
            screen,
            0,
            0,
            f"Please enlarge the terminal to at least "
            f"{MIN_TERMINAL_WIDTH} x {MIN_TERMINAL_HEIGHT}.",
        )
        screen.refresh()
        return

    safe_addstr(
        screen,
        1,
        2,
        "SUDOKU TERMINAL",
        curses.color_pair(1) | curses.A_BOLD,
    )
    timer_text = f"◷ {format_elapsed_time(elapsed_seconds)}"
    timer_left = width - len(timer_text) - 2
    safe_addstr(
        screen,
        1,
        timer_left,
        timer_text,
        curses.color_pair(1) | curses.A_BOLD,
    )
    left = max(2, (width - BOARD_WIDTH) // 2)
    top = 4
    grid_attr = curses.color_pair(7) | curses.A_BOLD

    safe_addstr(screen, top, left, make_horizontal_border("top"), grid_attr)

    for row in range(BOARD_SIZE):
        y = top + 1 + row * 2
        safe_addstr(screen, y, left, "║", grid_attr)

        for col in range(BOARD_SIZE):
            x = left + 1 + col * 4
            value = board[row][col]
            same_row, same_col, same_box = is_in_selected_section(
                row,
                col,
                selected_row,
                selected_col,
            )
            selected_value = board[selected_row][selected_col]

            if (row, col) == (selected_row, selected_col):
                attribute = curses.color_pair(5) | curses.A_BOLD
                text = str(value) if value != "_" else " "
            elif (
                selected_value != "_"
                and value != "_"
                and value == selected_value
            ):
                attribute = curses.color_pair(9) | curses.A_BOLD
                text = str(value)
            elif same_row or same_col:
                attribute = curses.color_pair(8) | curses.A_BOLD
                if puzzle[row][col] != "_" or value != "_":
                    text = str(value)
                else:
                    text = "·"
            elif same_box:
                attribute = curses.color_pair(10) | curses.A_BOLD
                if puzzle[row][col] != "_" or value != "_":
                    text = str(value)
                else:
                    text = "·"
            elif puzzle[row][col] != "_":
                attribute = curses.color_pair(6) | curses.A_BOLD
                text = str(value)
            elif value == "_":
                attribute = curses.color_pair(7)
                text = "·"
            else:
                attribute = curses.color_pair(2) | curses.A_BOLD
                text = str(value)

            safe_addstr(screen, y, x, f" {text} ", attribute)

            if col != 8:
                separator = "║" if col in (2, 5) else "│"
                safe_addstr(screen, y, x + 3, separator, grid_attr)

        safe_addstr(screen, y, left + 36, "║", grid_attr)

        if row != 8:
            safe_addstr(
                screen,
                y + 1,
                left,
                make_horizontal_border("middle" if row in (2, 5) else "normal"),
                grid_attr,
            )

    safe_addstr(
        screen,
        top + 18,
        left,
        make_horizontal_border("bottom"),
        grid_attr,
    )

    footer_left = 2
    status_y = top + 19
    legend_y = top + 20
    box_number = (selected_row // 3) * 3 + (selected_col // 3) + 1
    legend_text = (
        f"SECTION {box_number}",
        f"    ROW {selected_row + 1}",
        f"  COLUMN {selected_col + 1}",
        "    MATCH",
    )
    draw_colored_segments(
        screen,
        legend_y,
        2,
        (
            (legend_text[0], curses.color_pair(10) | curses.A_BOLD),
            (legend_text[1], curses.color_pair(8) | curses.A_BOLD),
            (legend_text[2], curses.color_pair(8) | curses.A_BOLD),
            (legend_text[3], curses.color_pair(9) | curses.A_BOLD),
        ),
    )

    controls_y = legend_y + 2
    draw_colored_segments(
        screen,
        controls_y,
        2,
        (
            ("← ↑ ↓ → ", curses.color_pair(8) | curses.A_BOLD),
            ("MOVE", curses.color_pair(3)),
            ("    ", curses.color_pair(3)),
            ("1–9 ", curses.color_pair(2) | curses.A_BOLD),
            ("ENTER", curses.color_pair(3)),
            ("    ", curses.color_pair(3)),
            ("0 ", curses.color_pair(10) | curses.A_BOLD),
            ("CLEAR", curses.color_pair(3)),
            ("    ", curses.color_pair(3)),
            ("Q ", curses.color_pair(4) | curses.A_BOLD),
            ("QUIT", curses.color_pair(3)),
        ),
    )

    if status:
        status_pair = (
            curses.color_pair(13)
            if status.startswith(("Placed", "Cell cleared"))
            else curses.color_pair(14)
        )
        safe_addstr(
            screen,
            status_y,
            footer_left,
            status[:FOOTER_WIDTH],
            status_pair | curses.A_BOLD,
        )

    screen.refresh()


def play_curses_game(screen: curses.window, difficulty: int) -> str:
    """Run the interactive game with live timer updates."""
    puzzle, solution = generate_sudoku_puzzle(difficulty)
    board = [row.copy() for row in puzzle]
    selected_row, selected_col = 0, 0
    start_time = time.monotonic()
    status = ""

    while True:
        elapsed_seconds = time.monotonic() - start_time
        draw_curses_board(
            screen,
            board,
            puzzle,
            elapsed_seconds,
            selected_row,
            selected_col,
            status,
        )

        key = screen.getch()
        if key in (ord("q"), ord("Q")):
            return "quit"
        if key == curses.KEY_UP:
            selected_row = max(0, selected_row - 1)
        elif key == curses.KEY_DOWN:
            selected_row = min(8, selected_row + 1)
        elif key == curses.KEY_LEFT:
            selected_col = max(0, selected_col - 1)
        elif key == curses.KEY_RIGHT:
            selected_col = min(8, selected_col + 1)
        elif key in (ord("0"), curses.KEY_BACKSPACE, 127, 8):
            if puzzle[selected_row][selected_col] == "_":
                board[selected_row][selected_col] = "_"
                status = "Cell cleared."
            else:
                status = "Fixed value; cannot clear."
        elif ord("1") <= key <= ord("9"):
            num = key - ord("0")
            if puzzle[selected_row][selected_col] != "_":
                status = "Fixed value; cannot change."
            elif is_valid_placement(board, selected_row, selected_col, num):
                board[selected_row][selected_col] = num
                status = f"Placed {num}."
                if is_board_complete(board, solution):
                    elapsed_seconds = time.monotonic() - start_time
                    draw_curses_board(
                        screen, board, puzzle, elapsed_seconds,
                        selected_row, selected_col,
                        f"Puzzle solved in {format_elapsed_time(elapsed_seconds)}!",
                    )
                    screen.nodelay(False)
                    height, _ = screen.getmaxyx()
                    safe_addstr(
                        screen,
                        height - 1,
                        2,
                        "Press ENTER to continue.",
                        curses.A_BOLD,
                    )
                    screen.refresh()
                    while True:
                        completion_key = screen.getch()
                        if completion_key in (ord("q"), ord("Q")):
                            return "quit"
                        if completion_key in (10, 13):
                            return "solved"
            else:
                status = "Conflict: check row, column, and box."

        time.sleep(0.05)


def curses_main(screen: curses.window) -> None:
    """Application entry point for the curses interface."""
    while True:
        difficulty = choose_difficulty(screen)
        if difficulty == 0:
            break

        if play_curses_game(screen, difficulty) == "quit":
            break


def main() -> None:
    """Application entry point."""
    parser = argparse.ArgumentParser(
        description="Play Sudoku in a terminal.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="Sudoku Terminal 1.0.0",
    )
    parser.parse_args()
    curses.wrapper(curses_main)


if __name__ == "__main__":
    main()

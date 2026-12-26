# Sudoku Terminal

A terminal-based Sudoku game built with Python and `curses`. The project
generates uniquely solvable puzzles, validates player moves, tracks elapsed
time, and provides clear visual cues for the active row, column, 3×3 section,
and matching values.

## Overview

Sudoku Terminal combines backtracking-based puzzle generation with unique-solution
verification, terminal UI design, move validation, and unit-tested game logic.
The project has no third-party runtime dependencies.

## Features

- Easy, Medium, and Hard difficulty modes
- Random puzzles with exactly one solution
- Arrow-key navigation
- Live elapsed-time display
- Active row, column, and 3×3 section highlighting
- Matching-number highlighting
- Fixed, entered, empty, selected, and matching-value styles
- Conflict feedback and fixed-value protection
- Unicode line-grid and terminal-safe rendering

## Requirements

- Python 3.10 or newer
- macOS or Linux
- A terminal at least 62 columns wide and 28 rows high
- A terminal that supports curses and ANSI color

Windows support is not included because the standard-library `curses`
implementation differs across platforms.

## Installation

```bash
git clone https://github.com/henryhhui/sudoku-terminal.git
cd sudoku-terminal
```

No third-party packages are required.

## Run

```bash
python3 main.py
```

Select a difficulty with the arrow keys and press Enter to start.

## Controls

| Key | Action |
| --- | --- |
| Arrow keys | Move the selected cell |
| `1`–`9` | Enter a number |
| `0` or Backspace | Clear an editable cell |
| `Q` | Quit |

## How to Play

Complete the 9×9 grid so every:

- Row contains 1–9 exactly once
- Column contains 1–9 exactly once
- 3×3 section contains 1–9 exactly once

Dots represent empty cells. White values are fixed puzzle values. Green values
are entries made during the game. The yellow cursor identifies the active cell,
and magenta highlights matching values.

## Puzzle Verification

The generator creates a complete valid board using backtracking, removes cells,
and checks that the puzzle still has exactly one solution. This prevents
unsolvable puzzles and puzzles with multiple valid answers.

Completion is verified against the generated solution rather than only checking
whether all cells are filled.

## Testing

Run all unit tests:

```bash
python3 -m unittest discover -s tests -v
```

The test suite covers:

- Unique-solution puzzle generation
- Board completion and wrong-solution detection
- Difficulty-specific blank counts
- Row, column, and 3×3 move validation
- Border geometry and active-section behavior

## Project Structure

```text
sudoku-terminal/
├── main.py          # Game logic, puzzle generation, and terminal interface
├── tests/
│   └── test_main.py # Unit tests
├── README.md
├── LICENSE
└── .gitignore
```

## License

Released under the [MIT License](LICENSE).

## Acknowledgements

This project originated from a group project for **ENGG1330 Computer
Programming I**, a course at **The University of Hong Kong (HKU)**.

The project was further refactored and redesigned by
[Henry Hui](https://github.com/henryhhui).

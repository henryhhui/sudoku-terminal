# Sudoku Terminal

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Linux-lightgrey)

A focused, terminal-based Sudoku game built with Python and the standard
library `curses` interface. It generates valid puzzles with unique solutions,
tracks elapsed time, validates moves, and provides accessible visual cues for
active rows, columns, 3×3 sections, and matching numbers.

## Features

- Easy, Medium, and Hard difficulty levels
- Randomly generated puzzles with exactly one solution
- Backtracking-based puzzle generation and validation
- Arrow-key navigation
- Live elapsed-time display
- Row, column, and 3×3 move highlighting
- Fixed, entered, empty, selected, and matching-value styles
- Conflict feedback and fixed-value protection
- Unicode line-grid display
- No runtime dependencies outside the Python standard library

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

Select a difficulty and use the arrow keys to move the cursor.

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
and magenta highlights matching numbers.

## Testing

Run all unit tests:

```bash
python3 -m unittest discover -s tests -v
```

The tests cover unique-solution generation, move validation, board completion,
difficulty blanks, border geometry, and active-section behavior.

## Project Structure

```text
sudoku-terminal/
├── main.py          # Application entry point and game implementation
├── tests/
│   └── test_main.py # Unit tests
├── README.md
├── LICENSE
└── .gitignore
```

## License

Released under the [MIT License](LICENSE).

## Author

Created by [Henry Hui](https://github.com/henryhhui).

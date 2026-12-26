# Chess

A two-player chess game for one computer, written in Python with [Pygame](https://www.pygame.org/). Both sides are played by hand on the same machine.

> **Next step:** turn this into a chess bot that you can play against.

## Features

- 800×800 board with drag-and-drop moves
- Highlights the dragged piece's legal moves, the last move played and the square under the mouse
- Rank (1–8) and file (a–h) labels on the board
- Rules supported:
  - Movement for every piece
  - Moves that would leave your own king in check are not allowed
  - Castling on both sides
  - En passant
  - Pawn promotion (always to a queen)
- Sounds for moves and captures
- Four colour themes: green, brown, blue and grey

## Controls

| Input | Action |
| --- | --- |
| Drag a piece to a highlighted square | Make a move |
| `T` | Switch to the next theme |
| `R` | Restart the game |
| Close the window | Quit |

White moves first, and players alternate turns.

## Requirements

- Python 3.12 (the version the project was built with; other 3.x versions will probably work)
- Pygame

```bash
pip install pygame
```

## Running

Run the game from inside `src/`. Image and sound files are loaded with relative paths such as `assets/sounds/move.wav`, so they are only found when `src/` is the working directory.

```bash
cd src
python3 main.py
```

## Building a standalone app

To build the game into one executable with PyInstaller, use the full command in `command.txt`. Run it from inside `src/`:

```bash
pip install pyinstaller
cd src
# paste the command from ../command.txt
```

The command bundles every image and sound in `assets/`, uses `chess.icns` as the icon and writes the executable to `src/dist/main`.

## Project structure

```
Chess/
├── command.txt        # PyInstaller build command
├── main.spec          # PyInstaller spec
└── src/
    ├── main.py        # Entry point and event loop
    ├── game.py        # Game state and drawing
    ├── board.py       # Board, move generation and rules
    ├── piece.py       # Piece classes and material values
    ├── square.py      # One board square
    ├── move.py        # Move (initial square -> final square)
    ├── dragger.py     # Drag-and-drop state
    ├── config.py      # Themes, font and sounds
    ├── theme.py       # Theme colour sets
    ├── color.py       # Light/dark colour pair
    ├── sound.py       # Wrapper around pygame.mixer.Sound
    ├── const.py       # Screen and board sizes
    └── assets/
        ├── images/    # Piece images at 80px and 128px
        └── sounds/    # move.wav, capture.wav
```

| Module | Responsibility |
| --- | --- |
| `main.py` | `Main` class: sets up the window and runs the Pygame loop. Handles mouse clicks, drags and releases, and the `T` and `R` keys. |
| `game.py` | `Game` class: tracks whose turn it is (`next_player`), draws the board, pieces, highlights and hover outline (`show_*` methods), plays sounds and resets the game. |
| `board.py` | `Board` class: holds the 8×8 `squares` grid and generates moves (`calc_moves`). Also applies moves (`move`), tests for check (`in_check`) and handles castling, en passant and promotion. |
| `piece.py` | The `Piece` base class and its subclasses `Pawn`, `Knight`, `Bishop`, `Rook`, `Queen` and `King`. |
| `square.py` / `move.py` | Simple value objects. A `Square` has a row, a column and an optional piece. A `Move` has an initial and a final square. |
| `dragger.py`, `config.py`, `theme.py`, `color.py`, `sound.py`, `const.py` | Support code for the UI. |

## How the board works

These are the details that matter for the bot.

- **Coordinates:** `board.squares[row][col]`. Row 0 is black's back rank (rank 8) and row 7 is white's (rank 1). Column 0 is the a-file.
- **Colours** are the strings `"white"` and `"black"`.
- **Move generation** works one piece at a time: `board.calc_moves(piece, row, col, bool=True)` fills `piece.moves` with that piece's legal moves. With `bool=False` it returns pseudo-legal moves and skips the check test. There is no function yet that returns every legal move for one side.
- **Making a move:** `board.move(piece, move)` updates the board, and `board.set_true_en_passant(piece)` then updates the en passant flags. `game.next_turn()` switches sides.
- **Material values** are already set on every piece (`piece.value`). They are negative for black, so summing them gives a basic evaluation from white's side:

  | Pawn | Knight | Bishop | Rook | Queen | King |
  | --- | --- | --- | --- | --- | --- |
  | 1 | 3 | 3.001 | 5 | 9 | 10000 |

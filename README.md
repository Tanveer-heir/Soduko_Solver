# Sudoku Solver & Puzzle Generator (Python CLI)

A Python command-line application to solve, create, visualize, and interact with Sudoku puzzles.  
Includes custom board entry, hints, possible value check, board validation, solution visualization, puzzle generator, difficulty detection, save/load, and timer.

---

## Features

- **Custom Board Input**: Enter your own puzzle for solving flexibility.
- **Board Validation**: Checks for rule violations before solving.
- **Visual Solver**: Watch the board fill cell-by-cell.
- **Hints**: Display valid numbers for the next empty cell.
- **Show All Possible Numbers**: See all possible values for all empty cells.
- **Random Puzzle Generator**: Instantly create fresh, solvable boards.
- **Difficulty Detection**: Estimate challenge level of generated puzzles.
- **Timer**: Tracks how long solutions take.
- **Save & Load Boards**: Store boards for later or resume solving.
- **Clear Grid Display**: Dots for blanks, 3x3 grid lines for clarity.

---

## How to Run

1. **Requirements:**  
   - Python 3.x (no extra packages required)

2. **Usage:**  
   - Download `sudoku_solver.py` to your machine
   - Run in console:  
     ```
     python sudoku_solver.py
     ```

---

## Usage Instructions

### Choose Your Puzzle Source

- `y` → Enter your own puzzle (row by row)
- `n` → Use the default sample puzzle
- `g` → Generate a random puzzle and see its difficulty
- `l` → Load a previously saved puzzle file

### Select an Action

- `solve` → Solve the puzzle instantly
- `visual` → Watch the solver fill the board step-by-step
- `hint` → Show possible numbers for the next empty cell
- `showposs` → Display all valid numbers for every empty cell
- `save` → Save the current board to a file
- `load` → Load a saved board from file

### Results

- The board and any relevant messages (solved, invalid, unsolvable) display automatically.

---

## Example Session

Sudoku Solver & Features

Enter your own board (y), use default (n), or generate random (g)? g

Generated Puzzle:
7 . 2 | . 6 . | . . .
. 4 . | 5 . . | . 2 .
...

Difficulty: Medium

Choose an action: 'solve', 'visual', 'hint', 'showposs', 'save', 'load': visual


---

## Save/Load Format

- Boards are saved as Python pickled lists (`sudoku_save.pkl` by default).

---

## License

MIT License (see LICENSE file for details).

---

## Author

Created by Tanveer Singh  
Pull requests and suggestions are welcome—submit via Issues or PR!

---

## Contributions

All improvements, feature requests, and bug reports are welcome!

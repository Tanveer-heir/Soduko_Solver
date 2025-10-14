import time
import random
import pickle

def print_board(board):
    for i in range(len(board)):
        if i % 3 == 0 and i != 0:
            print("-" * 25)
        for j in range(len(board[0])):
            if j % 3 == 0 and j != 0:
                print(" | ", end="")
            cell = str(board[i][j]) if board[i][j] != 0 else "."
            if j == 8:
                print(cell)
            else:
                print(cell + " ", end="")

def input_board():
    board = []
    print("Enter your Sudoku board row by row. Use 0 for empty cells:")
    for i in range(9):
        while True:
            row = input(f"Row {i+1}: ").strip().split()
            if len(row) == 9 and all(x.isdigit() and 0 <= int(x) <= 9 for x in row):
                board.append([int(x) for x in row])
                break
            else:
                print("Each row must have 9 numbers (0-9). Please try again.")
    return board

def find_empty(board):
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == 0:
                return (i, j)
    return None

def valid(board, num, pos):
    for i in range(len(board[0])):
        if board[pos[0]][i] == num and pos[1] != i:
            return False
    for i in range(len(board)):
        if board[i][pos[1]] == num and pos[0] != i:
            return False
    box_x = pos[1] // 3
    box_y = pos[0] // 3
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False
    return True

def is_initial_board_valid(board):
    for i in range(9):
        for j in range(9):
            num = board[i][j]
            if num != 0:
                board[i][j] = 0
                if not valid(board, num, (i, j)):
                    board[i][j] = num
                    return False
                board[i][j] = num
    return True

def solve(board):
    find = find_empty(board)
    if not find:
        return True
    row, col = find

    for i in range(1, 10):
        if valid(board, i, (row, col)):
            board[row][col] = i
            if solve(board):
                return True
            board[row][col] = 0
    return False

def solve_visual(board, delay=0.5):
    find = find_empty(board)
    if not find:
        return True
    row, col = find

    for i in range(1, 10):
        if valid(board, i, (row, col)):
            board[row][col] = i
            print_board(board)
            print("\n")
            time.sleep(delay)
            if solve_visual(board, delay):
                return True
            board[row][col] = 0
    return False

def save_board(board, filename="sudoku_save.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(board, f)
    print("Board saved!")

def load_board(filename="sudoku_save.pkl"):
    with open(filename, "rb") as f:
        board = pickle.load(f)
    return board

def get_possible_numbers(board, pos):
    possibilities = []
    for num in range(1, 10):
        if valid(board, num, pos):
            possibilities.append(num)
    return possibilities

def show_all_possible_numbers(board):
    print("Possible numbers for each empty cell:")
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                nums = get_possible_numbers(board, (i, j))
                print(f"Cell ({i+1},{j+1}): {nums}")

def give_hint(board):
    find = find_empty(board)
    if not find:
        print("Board is complete!")
        return
    row, col = find
    possibilities = get_possible_numbers(board, (row, col))
    print(f"Hint: For cell ({row+1},{col+1}), possible values are {possibilities}")

#--- Puzzle Generator (simple version, ensures solvable, not difficulty controlled)
def generate_puzzle():
    board = [[0]*9 for _ in range(9)]
    # Fill the diagonal boxes for easier randomization
    for k in range(0,9,3):
        nums = random.sample(range(1,10), 9)
        for i in range(3):
            for j in range(3):
                board[k+i][k+j] = nums.pop()
    solve(board)
    # Remove random cells
    removed = 0
    attempts = 55  # Controls difficulty (more attempts = easier)
    while removed < attempts:
        i, j = random.randint(0,8), random.randint(0,8)
        if board[i][j] != 0:
            board[i][j] = 0
            removed += 1
    return board

def puzzle_difficulty(board):
    filled = sum(row.count(0) for row in board)
    if filled < 35:
        return "Easy"
    elif filled < 50:
        return "Medium"
    else:
        return "Hard"

if __name__ == "__main__":
    print("Sudoku Solver & Features\n")
    use_custom = input("Enter your own board (y), use default (n), or generate random (g)?: ").lower()
    if use_custom == 'y':
        sudoku_board = input_board()
    elif use_custom == 'g':
        sudoku_board = generate_puzzle()
        print("\nGenerated Puzzle:")
        print_board(sudoku_board)
        print(f"Difficulty: {puzzle_difficulty(sudoku_board)}")
    elif use_custom == 'l':
        sudoku_board = load_board()
        print("\nLoaded Board:")
        print_board(sudoku_board)
    else:
        sudoku_board = [
            [7,8,0,4,0,0,1,2,0],
            [6,0,0,0,7,5,0,0,9],
            [0,0,0,6,0,1,0,7,8],
            [0,0,7,0,4,0,2,6,0],
            [0,0,1,0,5,0,9,3,0],
            [9,0,4,0,6,0,0,0,5],
            [0,7,0,3,0,0,0,1,2],
            [1,2,0,0,0,7,4,0,0],
            [0,4,9,2,0,6,0,0,7]
        ]
    print("\nOriginal Board:")
    print_board(sudoku_board)

    action = input("\nChoose an action: 'solve', 'visual', 'hint', 'showposs', 'save', 'load': ").lower()
    if action == 'save':
        save_board(sudoku_board)
    elif action == 'load':
        sudoku_board = load_board()
        print_board(sudoku_board)
    elif action == 'hint':
        give_hint(sudoku_board)
    elif action == 'showposs':
        show_all_possible_numbers(sudoku_board)
    else:
        if not is_initial_board_valid(sudoku_board):
            print("Invalid board! Initial numbers conflict with Sudoku rules.")
        else:
            start_time = time.time()
            print("\nSolving Board:")
            if action == 'visual':
                solved = solve_visual(sudoku_board)
            else:
                solved = solve(sudoku_board)
            elapsed_time = time.time() - start_time
            if solved:
                print("\nSolved Board:")
                print_board(sudoku_board)
                print(f"Solved in {elapsed_time:.2f} seconds.")
            else:
                print("No solution exists for the given Sudoku board.")


import time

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

if __name__ == "__main__":
    print("Sudoku Solver")
    use_custom = input("Do you want to enter your own board? (y/n): ")
    if use_custom.lower() == 'y':
        sudoku_board = input_board()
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
    
    if not is_initial_board_valid(sudoku_board):
        print("Invalid board! Initial numbers conflict with Sudoku rules.")
    else:
        visual = input("\nDo you want a visual step-by-step solution? (y/n): ")
        print("\nSolving Board:\n")
        if visual.lower() == 'y':
            solved = solve_visual(sudoku_board)
        else:
            solved = solve(sudoku_board)

        if solved:
            print("\nSolved Board:")
            print_board(sudoku_board)
        else:
            print("No solution exists for the given Sudoku board.")

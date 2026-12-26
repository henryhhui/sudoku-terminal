import random
import time

# Color codes
BLUE = '\033[94m'
GREEN = '\033[92m'
BRIGHT = '\033[1m'
RESET_ALL = '\033[0m'

# Function to generate a sudoku board based on the chosen difficulty level
def generate_sudoku_board(difficulty):
    board = [[0 for _ in range(9)] for _ in range(9)]

    # Function to check if a number is valid in a given position
    def is_valid(board, row, col, num):
        # Check if number exists in the same row
        if num in board[row]:
            return False

        # Check if number exists in the same column
        if num in [board[i][col] for i in range(9)]:
            return False

        # Check if number exists in the same 3x3 block
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if board[i][j] == num:
                    return False

        return True

    # Function to solve the sudoku board using backtracking
    def solve(board):
        # Iterate through each cell in the board
        for row in range(9):
            for col in range(9):
                # Check if the cell is empty
                if board[row][col] == 0:
                    # Generate 9 random numbers
                    numbers = random.sample(range(1, 10), 9)
                    # Try each number until a valid number is found
                    for num in numbers:
                        # Check if the number is valid in the current position
                        if is_valid(board, row, col, num):
                            # If valid, set the number in the cell
                            board[row][col] = num
                            # Recursively call solve function
                            if solve(board):
                                return True
                            # If no valid number is found, reset the cell to 0 and try the next number
                            board[row][col] = 0
                    # If no valid number is found for the current cell, return False
                    return False
        # If all cells are filled, return True
        return True

    solve(board)

    # Hide numbers based on difficulty
    difficulit_rank = {1: 25, 2: 30, 3 : 40}
    num_to_hide = difficulit_rank[difficulty]

    # Ensure no row col repeat
    list_change = []
    for _ in range(num_to_hide):
        while True:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            if [row, col] not in list_change:
                list_change.append([row, col])
                board[row][col] = "_"
                break
    return(board)

# Function to print the sudoku board
def print_board(board, original_board, elapsed_time):
    print()
    minutes = int(elapsed_time // 60)
    seconds = int(elapsed_time % 60)
    print(f"{BRIGHT}{BLUE}Elapsed Time: {minutes:02}:{seconds:02}{RESET_ALL}")
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print(f"{BRIGHT}{BLUE}{'-' * 21}")

        for j in range(9):
            if j % 3 == 0 and j != 0:
                print(f"{BRIGHT}{BLUE}|", end=" ")

            num = board[i][j]
            original_num = original_board[i][j]

            if num == '_':
                print(f"{BRIGHT}{BLUE}{original_num}", end=" ")
            else:
                if num == original_num:
                    print(f"{BRIGHT}{BLUE}{num}", end=" ")
                else:
                    print(f"{BRIGHT}{GREEN}{num}", end=" ")

        print(RESET_ALL)
    print()

# Function to check if a move is valid
def is_valid_move(board, row, col, num):
    if not((0 <= row < 9) and (0 <= col < 9) and (0 < num <= 9)):
        return False

    # Check if number exists in the same row
    if num in board[row]:
        return False

    # Check if number exists in the same column
    if num in [board[i][col] for i in range(9)]:
        return False
    
    # Check if number exists in the same 3x3 block
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False

    return True

# Function to check if the board is full
def check_full(board):
    for row in board:
        for col in range(9):
            if row[col] == '_':
                return False
    return True
    
# Function to display the menu and choose the difficulty level
def menu():
    print("========================================")
    print("            ENGG1330 SUDOKU             ")
    print("========================================")
    print("\nWelcome to ENGG1330 SUDOKU, here’s what you need to know:")
    print("\n  ||  Fill empty cells ('_') with numbers from 1 to 9")
    print("  ||  Enter row, column, and number (e.g. 3 5 7)")
    print("  ||  Enter the number 0 to delete number you input (e.g. 4 3 0)")
    print("  ||  Enter 'Q' to exit the game")
    print("  ||  Increase the terminal size for a better experience")
    print("  ||  Select difficulty from 1 to 3 and start game")
    print("\nTrain your Logic and Have FUN!!")

# Function to start the timer
def start_timer():
    return time.time()

# Function to stop the timer and calculate the elapsed time
def stop_timer(start_time):
    return time.time() - start_time

# Main function to start the sudoku game
def main():
    menu()
    while True:
        try:
            level = input("\nEnter difficulty level (1-3): ")
            if level not in ['1', '2', '3']:
                raise ValueError("Invalid input. Please enter a difficulty level between 1 and 3.")
            else:
                break
        except ValueError as e:
            print("Invalid input. Please enter a difficulty level between 1 and 3.")
    original_board = generate_sudoku_board(int(level))
    board = [[col if col != '_' else '_' for col in row] for row in original_board]

    # Start the timer
    start_time = start_timer()

    while True:
        # Calculate elapsed time for each move
        elapsed_time = stop_timer(start_time)
        print_board(board, original_board, elapsed_time)

        action = input("Enter your move (row col num): ")

        if action.lower() == "q":
            # Stop the timer when the player quits the game
            print("Quitting the game...")
            break

        # Inside the while loop in the main function
        else:
            try:
                row, col, num = map(int, action.split())
                if num == 0:
                    if board[row - 1][col - 1] == '_':
                        print("Invalid move, space already empty.")
                    elif original_board[row - 1][col - 1] != '_':
                        print("Invalid move, cannot remove fixed block.")
                    else:
                        board[row - 1][col - 1] = '_'
                elif is_valid_move(board, row - 1, col - 1, num):
                    board[row - 1][col - 1] = num
                    if check_full(board):
                        # Stop the timer when the player solves the puzzle
                        print_board(board, original_board, elapsed_time)
                        minutes = int(elapsed_time // 60)
                        seconds = int(elapsed_time % 60)
                        print(f"Congratulations! You solved the puzzle in {minutes} minutes and {seconds} seconds!")
                        return # Exit the function when the puzzle is solved
                else:
                    print("Invalid move. Try again.")
            except ValueError:
                print("Invalid input. Try again.")
    print("Thank you for playing!")
 
main()

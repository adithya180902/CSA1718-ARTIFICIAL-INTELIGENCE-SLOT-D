# 8 Queen Problem using Backtracking

N = 8

# Create an empty chessboard
board = [[0 for i in range(N)] for j in range(N)]


# Function to check whether a queen can be placed
def is_safe(row, col):

    # Check same column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper left diagonal
    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:

        if board[i][j] == 1:
            return False

        i -= 1
        j -= 1

    # Check upper right diagonal
    i = row - 1
    j = col + 1

    while i >= 0 and j < N:

        if board[i][j] == 1:
            return False

        i -= 1
        j += 1

    return True


# Backtracking function
def solve_queens(row):

    # All 8 queens are placed
    if row == N:
        return True

    # Try placing queen in each column
    for col in range(N):

        if is_safe(row, col):

            board[row][col] = 1

            # Move to the next row
            if solve_queens(row + 1):
                return True

            # Backtrack
            board[row][col] = 0

    return False


# Function to display chessboard
def display_board():

    for row in range(N):

        for col in range(N):

            if board[row][col] == 1:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()


# Main program
print("  8 QUEEN PROBLEM")
print("  USING BACKTRACKING")

if solve_queens(0):

    print("\nSolution Found!\n")

    print("Chessboard Arrangement:\n")

    display_board()

    print("\nAll 8 Queens placed successfully!")

else:

    print("\nNo Solution Found!")

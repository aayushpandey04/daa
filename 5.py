
def print_board(board):
    for row in board:
        print(" ".join(str(x) for x in row))
    print()

def is_safe(board, row, col, n):
    for i in range(row):
        if board[i][col] == 1:
            return False

        if col - row + i >= 0 and board[i][col - row + i] == 1:
            return False

        if col + row - i < n and board[i][col + row - i] == 1:
            return False

    return True

def solve(board, row, n):
    if row == n:
        print_board(board)
        return True

    found = False

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1
            if solve(board, row + 1, n):
                found = True
            board[row][col] = 0

    return found

def n_queens():
    n = int(input("Enter N: "))

    if n <= 0:
        print("Enter a positive value of N.")
        return

    r, c = map(int, input("Enter first queen position (row col): ").split())

    if r < 1 or r > n or c < 1 or c > n:
        print("Invalid queen position.")
        return

    board = [[0] * n for _ in range(n)]

    if not is_safe(board, r - 1, c - 1, n):
        print("Invalid queen position.")
        return

    board[r - 1][c - 1] = 1

    print("\nInitial board:")
    print_board(board)

    print("Solutions:\n")

    board_copy = [row[:] for row in board]

    if not solve(board, 0, n):
        print("No solution exists for the given position.")

if __name__ == "__main__":
    n_queens()

def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True


def solve_n_queens(n):
    solutions = []

    def backtrack(row, board):
        if row == n:
            solutions.append(board[:])
            print_solution(board, n)
            return

        for col in range(n):
            if is_safe(board, row, col):
                backtrack(row + 1, board + [col])

    backtrack(0, [])

    print(f"\nTotal Solutions: {len(solutions)}")
    return solutions


def print_solution(board, n):
    print("\nSolution:")

    for row in range(n):
        line = ["♛" if board[row] == col else "." for col in range(n)]
        print(" ".join(line))

    print("=" * (2 * n - 1))


N = 4
solve_n_queens(N)
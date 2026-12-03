class Solution(object):
    def solveNQueens(self, n):
        """
        :type n: int
        :rtype: List[List[str]]
        """
        result = []
        board = [["."] * n for _ in range(n)]

        cols = set()
        diagonals = set()
        anti_diagonals = set()

        def backtrack(row):

            if row == n:
                result.append(["".join(r) for r in board])
                return

            for col in range(n):

                diag = row - col
                anti_diag = row + col

                if (col in cols or
                    diag in diagonals or
                    anti_diag in anti_diagonals):
                    continue

                board[row][col] = "Q"

                cols.add(col)
                diagonals.add(diag)
                anti_diagonals.add(anti_diag)

                backtrack(row + 1)

                board[row][col] = "."

                cols.remove(col)
                diagonals.remove(diag)
                anti_diagonals.remove(anti_diag)

        backtrack(0)

        return result
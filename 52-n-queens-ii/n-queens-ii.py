class Solution(object):
    def totalNQueens(self, n):
        cols = set()
        diagonals = set()
        anti_diagonals = set()

        count = [0]

        def backtrack(row):
            if row == n:
                count[0] += 1
                return

            for col in range(n):
                diag = row - col
                anti_diag = row + col

                if (col in cols or
                    diag in diagonals or
                    anti_diag in anti_diagonals):
                    continue

                cols.add(col)
                diagonals.add(diag)
                anti_diagonals.add(anti_diag)

                backtrack(row + 1)

                cols.remove(col)
                diagonals.remove(diag)
                anti_diagonals.remove(anti_diag)

        backtrack(0)

        return count[0]
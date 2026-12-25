
class Solution:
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

                diagonal = row - col
                anti_diagonal = row + col

                if (col in cols or
                    diagonal in diagonals or
                    anti_diagonal in anti_diagonals):
                    continue

                cols.add(col)
                diagonals.add(diagonal)
                anti_diagonals.add(anti_diagonal)

                backtrack(row + 1)

                cols.remove(col)
                diagonals.remove(diagonal)
                anti_diagonals.remove(anti_diagonal)

        backtrack(0)

        return count[0]

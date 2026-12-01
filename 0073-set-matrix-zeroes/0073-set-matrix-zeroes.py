
class Solution:
    def setZeroes(self, matrix):

        rows = len(matrix)
        cols = len(matrix[0])

        # Check if first row contains zero
        first_row = False

        # Check if first column contains zero
        first_col = False

        for j in range(cols):
            if matrix[0][j] == 0:
                first_row = True

        for i in range(rows):
            if matrix[i][0] == 0:
                first_col = True

        # Mark rows and columns using first row and column
        for i in range(1, rows):
            for j in range(1, cols):

                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        # Set marked rows to zero
        for i in range(1, rows):
            if matrix[i][0] == 0:
                for j in range(cols):
                    matrix[i][j] = 0

        # Set marked columns to zero
        for j in range(1, cols):
            if matrix[0][j] == 0:
                for i in range(rows):
                    matrix[i][j] = 0

        # Set first row to zero if needed
        if first_row:
            for j in range(cols):
                matrix[0][j] = 0

        # Set first column to zero if needed
        if first_col:
            for i in range(rows):
                matrix[i][0] = 0

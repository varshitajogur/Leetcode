
class Solution:
    def isValidSudoku(self, board):

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):

                num = board[i][j]

                # Skip empty cells
                if num == ".":
                    continue

                # Find 3x3 box index
                box_index = (i // 3) * 3 + (j // 3)

                # Check duplicates
                if num in rows[i] or num in cols[j] or num in boxes[box_index]:
                    return False

                # Add number to sets
                rows[i].add(num)
                cols[j].add(num)
                boxes[box_index].add(num)

        return True

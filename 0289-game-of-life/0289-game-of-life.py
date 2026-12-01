
class Solution:
    def gameOfLife(self, board):

        rows = len(board)
        cols = len(board[0])

        for i in range(rows):
            for j in range(cols):

                live_neighbors = 0

                # Check all 8 neighbors
                for x in range(max(0, i - 1), min(rows, i + 2)):
                    for y in range(max(0, j - 1), min(cols, j + 2)):

                        if x == i and y == j:
                            continue

                        if board[x][y] == 1 or board[x][y] == 2:
                            live_neighbors += 1

                # Rule 1 and Rule 3:
                # Live cell dies
                if board[i][j] == 1:
                    if live_neighbors < 2 or live_neighbors > 3:
                        board[i][j] = 2

                # Rule 4:
                # Dead cell becomes live
                elif board[i][j] == 0:
                    if live_neighbors == 3:
                        board[i][j] = 3

        # Convert temporary states to final states
        for i in range(rows):
            for j in range(cols):

                if board[i][j] == 2:
                    board[i][j] = 0

                elif board[i][j] == 3:
                    board[i][j] = 1


from collections import deque

class Solution:
    def snakesAndLadders(self, board):
        n = len(board)
        target = n * n

        def get_position(s):
            r = (s - 1) // n
            c = (s - 1) % n

            row = n - 1 - r

            if r % 2 == 0:
                col = c
            else:
                col = n - 1 - c

            return row, col

        queue = deque([(1, 0)])
        visited = {1}

        while queue:
            curr, moves = queue.popleft()

            if curr == target:
                return moves

            for dice in range(1, 7):
                next_square = curr + dice

                if next_square > target:
                    break

                row, col = get_position(next_square)

                if board[row][col] != -1:
                    next_square = board[row][col]

                if next_square not in visited:
                    visited.add(next_square)
                    queue.append((next_square, moves + 1))

        return -1

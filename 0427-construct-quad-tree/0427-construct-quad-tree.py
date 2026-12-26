
class Solution:
    def construct(self, grid):

        def build(r, c, size):

            # Check if all values are the same
            value = grid[r][c]
            same = True

            for i in range(r, r + size):
                for j in range(c, c + size):
                    if grid[i][j] != value:
                        same = False
                        break
                if not same:
                    break

            # If all values are same, create leaf node
            if same:
                return Node(value == 1, True, None, None, None, None)

            # Divide into 4 quadrants
            half = size // 2

            topLeft = build(r, c, half)
            topRight = build(r, c + half, half)
            bottomLeft = build(r + half, c, half)
            bottomRight = build(r + half, c + half, half)

            # Create parent node
            return Node(
                True,
                False,
                topLeft,
                topRight,
                bottomLeft,
                bottomRight
            )

        return build(0, 0, len(grid))

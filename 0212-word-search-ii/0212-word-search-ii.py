
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Solution:
    def findWords(self, board, words):

        # Step 1: Build Trie
        root = TrieNode()

        for word in words:
            node = root

            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()

                node = node.children[char]

            node.word = word

        rows = len(board)
        cols = len(board[0])
        result = []

        # Step 2: DFS
        def dfs(r, c, node):

            char = board[r][c]

            if char not in node.children:
                return

            node = node.children[char]

            # Word found
            if node.word is not None:
                result.append(node.word)
                node.word = None  # Avoid duplicates

            # Mark cell as visited
            board[r][c] = '#'

            # Explore four directions
            directions = [(1, 0), (-1, 0),
                          (0, 1), (0, -1)]

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] != '#'):

                    dfs(nr, nc, node)

            # Backtrack
            board[r][c] = char

            # Remove empty Trie branches
            if not node.children:
                node.children.clear()

        # Step 3: Start DFS from every cell
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return result

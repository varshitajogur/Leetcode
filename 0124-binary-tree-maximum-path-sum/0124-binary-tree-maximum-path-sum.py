
class Solution:
    def maxPathSum(self, root):
        self.maximum = float('-inf')

        def dfs(node):
            if not node:
                return 0

            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            # Maximum path passing through current node
            path_sum = node.val + left + right

            self.maximum = max(self.maximum, path_sum)

            # Return the maximum one-sided path
            return node.val + max(left, right)

        dfs(root)
        return self.maximum

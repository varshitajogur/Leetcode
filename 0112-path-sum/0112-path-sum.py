
class Solution:
    def hasPathSum(self, root, targetSum):
        # If tree is empty
        if not root:
            return False

        # Check if current node is a leaf
        if not root.left and not root.right:
            return targetSum == root.val

        # Subtract current node value
        remaining = targetSum - root.val

        # Check left or right subtree
        return (self.hasPathSum(root.left, remaining) or
                self.hasPathSum(root.right, remaining))

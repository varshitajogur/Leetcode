
class Solution:
    def flatten(self, root):
        curr = root

        while curr:
            if curr.left:
                prev = curr.left

                # Find rightmost node
                while prev.right:
                    prev = prev.right

                # Connect right subtree
                prev.right = curr.right

                # Move left subtree to right
                curr.right = curr.left
                curr.left = None

            curr = curr.right

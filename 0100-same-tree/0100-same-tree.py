
class Solution:
    def isSameTree(self, p, q):
        # Both trees are empty
        if p is None and q is None:
            return True

        # One tree is empty
        if p is None or q is None:
            return False

        # Check node values
        if p.val != q.val:
            return False

        # Compare left and right subtrees
        return (self.isSameTree(p.left, q.left) and
                self.isSameTree(p.right, q.right))

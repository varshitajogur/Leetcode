
class Solution:
    def permute(self, nums):

        result = []
        path = []
        used = [False] * len(nums)

        def backtrack():

            # Base case
            if len(path) == len(nums):
                result.append(path[:])
                return

            # Explore all numbers
            for i in range(len(nums)):

                if used[i]:
                    continue

                # Choose
                path.append(nums[i])
                used[i] = True

                # Explore
                backtrack()

                # Undo choice
                path.pop()
                used[i] = False

        backtrack()

        return result

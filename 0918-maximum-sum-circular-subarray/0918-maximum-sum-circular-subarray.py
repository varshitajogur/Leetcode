
class Solution:
    def maxSubarraySumCircular(self, nums):
        total_sum = sum(nums)

        current_max = 0
        max_sum = nums[0]

        current_min = 0
        min_sum = nums[0]

        for num in nums:
            current_max = max(num, current_max + num)
            max_sum = max(max_sum, current_max)

            current_min = min(num, current_min + num)
            min_sum = min(min_sum, current_min)

        # All elements are negative
        if max_sum < 0:
            return max_sum

        circular_sum = total_sum - min_sum

        return max(max_sum, circular_sum)

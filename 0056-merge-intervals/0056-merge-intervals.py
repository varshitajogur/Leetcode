
class Solution:
    def merge(self, intervals):

        # Sort intervals by starting value
        intervals.sort(key=lambda x: x[0])

        result = []

        for interval in intervals:

            # If result is empty or no overlap
            if not result or result[-1][1] < interval[0]:
                result.append(interval)

            else:
                # Merge overlapping intervals
                result[-1][1] = max(result[-1][1], interval[1])

        return result


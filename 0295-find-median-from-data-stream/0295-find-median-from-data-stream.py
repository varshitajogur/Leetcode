import heapq

class MedianFinder:

    def __init__(self):
        self.small = []  # Max heap (lower half)
        self.large = []  # Min heap (upper half)

    def addNum(self, num):

        # Add number to max heap
        heapq.heappush(self.small, -num)

        # Ensure every element in small <= every element in large
        if self.large and -self.small[0] > self.large[0]:
            value = -heapq.heappop(self.small)
            heapq.heappush(self.large, value)

        # Balance the sizes of both heaps
        if len(self.small) > len(self.large) + 1:
            value = -heapq.heappop(self.small)
            heapq.heappush(self.large, value)

        elif len(self.large) > len(self.small):
            value = heapq.heappop(self.large)
            heapq.heappush(self.small, -value)

    def findMedian(self):

        if len(self.small) > len(self.large):
            return -self.small[0]

        return (-self.small[0] + self.large[0]) / 2.0
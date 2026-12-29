import heapq

class Solution:
    def findMaximizedCapital(self, k, w, profits, capital):

        projects = []

        for i in range(len(profits)):
            projects.append((capital[i], profits[i]))

        # Sort projects by required capital
        projects.sort()

        max_heap = []
        i = 0
        n = len(projects)

        for _ in range(k):

            # Add all affordable projects to the max heap
            while i < n and projects[i][0] <= w:
                heapq.heappush(max_heap, -projects[i][1])
                i += 1

            # No more projects can be started
            if not max_heap:
                break

            # Select the project with maximum profit
            w += -heapq.heappop(max_heap)

        return w
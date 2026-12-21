
class Solution:
    def findOrder(self, numCourses, prerequisites):

        from collections import deque

        # Create adjacency list
        graph = [[] for _ in range(numCourses)]

        # Track incoming edges
        indegree = [0] * numCourses

        # Build graph
        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        # Add courses with zero prerequisites
        queue = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        # Store course order
        result = []

        # BFS
        while queue:

            course = queue.popleft()
            result.append(course)

            for neighbor in graph[course]:

                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Check for cycle
        if len(result) == numCourses:
            return result

        return []

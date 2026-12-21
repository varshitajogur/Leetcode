
class Solution:
    def canFinish(self, numCourses, prerequisites):

        from collections import deque

        # Create adjacency list
        graph = [[] for _ in range(numCourses)]

        # Track incoming edges
        indegree = [0] * numCourses

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        # Add courses with no prerequisites
        queue = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        completed = 0

        # BFS
        while queue:

            course = queue.popleft()
            completed += 1

            for neighbor in graph[course]:

                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Check whether all courses are completed
        return completed == numCourses

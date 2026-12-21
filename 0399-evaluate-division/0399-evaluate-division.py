
class Solution:
    def calcEquation(self, equations, values, queries):

        graph = {}

        # Build the weighted graph
        for (a, b), value in zip(equations, values):

            if a not in graph:
                graph[a] = []

            if b not in graph:
                graph[b] = []

            graph[a].append((b, value))
            graph[b].append((a, 1 / value))

        # DFS function
        def dfs(start, end, visited):

            if start not in graph or end not in graph:
                return -1.0

            if start == end:
                return 1.0

            visited.add(start)

            for neighbor, weight in graph[start]:

                if neighbor not in visited:

                    result = dfs(neighbor, end, visited)

                    if result != -1.0:
                        return weight * result

            return -1.0

        # Process queries
        answers = []

        for a, b in queries:
            result = dfs(a, b, set())
            answers.append(result)

        return answers

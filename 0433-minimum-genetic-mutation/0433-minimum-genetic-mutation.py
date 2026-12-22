
from collections import deque

class Solution:
    def minMutation(self, startGene, endGene, bank):

        if startGene == endGene:
            return 0

        bank = set(bank)

        if endGene not in bank:
            return -1

        genes = ['A', 'C', 'G', 'T']

        queue = deque([(startGene, 0)])
        visited = set([startGene])

        while queue:
            current, mutations = queue.popleft()

            if current == endGene:
                return mutations

            for i in range(8):
                for gene in genes:

                    new_gene = (
                        current[:i] + gene + current[i+1:]
                    )

                    if new_gene in bank and new_gene not in visited:
                        visited.add(new_gene)
                        queue.append((new_gene, mutations + 1))

        return -1

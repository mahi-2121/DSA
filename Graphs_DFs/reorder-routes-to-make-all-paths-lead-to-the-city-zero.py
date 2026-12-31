from typing import List
from collections import defaultdict

class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:
        graph = defaultdict(list)

        for a, b in connections:
            graph[a].append((b, 1))
            graph[b].append((a, 0))

        visited = set()
        changes = 0

        def dfs(city):
            nonlocal changes
            visited.add(city)

            for neighbor, cost in graph[city]:
                if neighbor not in visited:
                    changes += cost
                    dfs(neighbor)

        dfs(0)

        return changes


from collections import deque
from typing import List

class Solution:
    def minScore(self, n: int, roads: List[List[int]]) -> int:

        adj = [[] for _ in range(n + 1)]

        # Build undirected graph
        for a, b, distance in roads:
            adj[a].append((b, distance))
            adj[b].append((a, distance))

        visited = [False] * (n + 1)

        q = deque([1])
        visited[1] = True

        ans = float('inf')

        # BFS
        while q:
            node = q.popleft()

            for neighbor, distance in adj[node]:

                ans = min(ans, distance)

                if not visited[neighbor]:
                    visited[neighbor] = True
                    q.append(neighbor)

        return ans

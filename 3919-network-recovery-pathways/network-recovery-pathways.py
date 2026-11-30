
from typing import List
from collections import deque

class Solution:
    def findMaxPathScore(self, edges: List[List[int]], online: List[bool], k: int) -> int:

        n = len(online)

        adj = [[] for _ in range(n)]
        indegree = [0] * n
        max_cost = 0

        for u, v, cost in edges:
            adj[u].append((v, cost))
            indegree[v] += 1
            max_cost = max(max_cost, cost)

        # Topological Sort
        q = deque()

        for i in range(n):
            if indegree[i] == 0:
                q.append(i)

        topo = []

        while q:
            u = q.popleft()
            topo.append(u)

            for v, cost in adj[u]:
                indegree[v] -= 1

                if indegree[v] == 0:
                    q.append(v)

        # Check whether a path exists for given score
        def canReach(score):

            INF = k + 1
            dist = [INF] * n
            dist[0] = 0

            for u in topo:

                if dist[u] == INF:
                    continue

                if not online[u]:
                    continue

                for v, cost in adj[u]:

                    if not online[v] or cost < score:
                        continue

                    new_cost = dist[u] + cost

                    if new_cost < dist[v] and new_cost <= k:
                        dist[v] = new_cost

            return dist[n - 1] <= k

        # No valid path
        if not canReach(0):
            return -1

        # Binary Search
        low = 0
        high = max_cost

        while low < high:

            mid = (low + high + 1) // 2

            if canReach(mid):
                low = mid
            else:
                high = mid - 1

        return low

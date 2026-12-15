
from collections import deque

class Solution:
    def nodeLevel(self, adj, x):
        V = len(adj)
        visited = [False] * V

        q = deque([(0, 0)])
        visited[0] = True

        while q:
            node, level = q.popleft()

            if node == x:
                return level

            for i in adj[node]:
                if not visited[i]:
                    visited[i] = True
                    q.append((i, level + 1))

        return -1

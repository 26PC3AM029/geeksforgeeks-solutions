
import heapq

class Solution:
    def shortestPath(self, adj, src, dest):
        V = len(adj)

        dist = [float('inf')] * (V + 1)
        dist[dest] = 0

        pq = [(0, dest)]

        while pq:
            d, u = heapq.heappop(pq)

            if d != dist[u]:
                continue

            for v, w in adj[u - 1]:
                nd = d + w

                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))

        if dist[src] == float('inf'):
            return [-1]

        ans = [src]
        u = src

        while u != dest:
            nxt = -1

            for v, w in adj[u - 1]:
                if dist[u] == w + dist[v]:
                    if nxt == -1 or v < nxt:
                        nxt = v

            if nxt == -1:
                return [-1]

            ans.append(nxt)
            u = nxt

        return ans


class Solution:
    def isEulerCircuit(self, adj):
        V = len(adj)
        odd = 0

        for i in range(V):
            if len(adj[i]) % 2 != 0:
                odd += 1

        # Check connectivity
        visited = [False] * V

        start = -1
        for i in range(V):
            if len(adj[i]) > 0:
                start = i
                break

        if start != -1:
            stack = [start]
            visited[start] = True

            while stack:
                u = stack.pop()

                for v in adj[u]:
                    if not visited[v]:
                        visited[v] = True
                        stack.append(v)

            for i in range(V):
                if len(adj[i]) > 0 and not visited[i]:
                    return 0

        if odd == 0:
            return 2
        elif odd == 2:
            return 1
        else:
            return 0


class Solution:
    def reachableRooms(self, n, gates):
        adj = [[] for _ in range(n)]
        rev = [[] for _ in range(n)]

        for u, v in gates:
            u -= 1
            v -= 1
            adj[u].append(v)
            rev[v].append(u)

        # First DFS: finishing order
        visited = [False] * n
        order = []

        for start in range(n):
            if visited[start]:
                continue

            stack = [(start, 0)]
            visited[start] = True

            while stack:
                node, i = stack[-1]

                if i < len(adj[node]):
                    nei = adj[node][i]
                    stack[-1] = (node, i + 1)

                    if not visited[nei]:
                        visited[nei] = True
                        stack.append((nei, 0))
                else:
                    order.append(node)
                    stack.pop()

        # Second DFS: find SCCs
        visited = [False] * n
        component = [-1] * n
        sizes = []
        count = 0

        for start in reversed(order):
            if visited[start]:
                continue

            stack = [start]
            visited[start] = True
            size = 0

            while stack:
                node = stack.pop()
                component[node] = count
                size += 1

                for nei in rev[node]:
                    if not visited[nei]:
                        visited[nei] = True
                        stack.append(nei)

            sizes.append(size)
            count += 1

        # Find sink components
        outgoing = [False] * count

        for u, v in gates:
            a = component[u - 1]
            b = component[v - 1]

            if a != b:
                outgoing[a] = True

        sinks = [i for i in range(count) if not outgoing[i]]

        if len(sinks) != 1:
            return 0

        return sizes[sinks[0]]

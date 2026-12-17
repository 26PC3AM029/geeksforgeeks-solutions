class Solution:
    def isTree(self, V, edges):
        parent = list(range(V))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(u, v):
            pu = find(u)
            pv = find(v)

            if pu == pv:
                return False

            parent[pu] = pv
            return True

        for u, v in edges:
            if not union(u, v):
                return False

        root = find(0)

        for i in range(1, V):
            if find(i) != root:
                return False

        return True
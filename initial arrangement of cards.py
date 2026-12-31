from collections import deque

class Solution:
    def rotation(self, n):
        q = deque()

        for k in range(n, 0, -1):
            q.appendleft(k)
            q.rotate(k)

        return list(q)
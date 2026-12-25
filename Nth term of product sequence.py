
class Solution:
    def findNthTerm(self, n, arr):
        MOD = 10**9 + 7
        k = len(arr)

        if n < k:
            return arr[n] % MOD

        from collections import deque

        q = deque(x % MOD for x in arr)

        product = 1
        zeros = 0

        for x in q:
            if x == 0:
                zeros += 1
            else:
                product = (product * x) % MOD

        for i in range(k, n + 1):
            val = 0 if zeros else product

            old = q.popleft()

            if old == 0:
                zeros -= 1
            else:
                product = (product * pow(old, MOD - 2, MOD)) % MOD

            q.append(val)

            if val == 0:
                zeros += 1
            else:
                product = (product * val) % MOD

        return val

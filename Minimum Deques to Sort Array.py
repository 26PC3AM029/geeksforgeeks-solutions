class Solution:
    def minDeques(self, arr):
        n = len(arr)

        if n <= 1:
            return n

        idx = sorted(range(n), key=lambda i: arr[i])

        ans = 1

        for i in range(1, n - 1):
            if idx[i] > idx[i - 1] and idx[i] > idx[i + 1]:
                ans += 1

        return ans
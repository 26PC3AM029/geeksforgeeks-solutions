class Solution:
    def bitonicArray(self, n, l, r):
        d = r - l

        if n < 3 or n > 2 * d + 1:
            return [-1]

        k = max(2, n - d)

        ans = list(range(r - k + 1, r + 1))
        ans += list(range(r - 1, r - (n - k) - 1, -1))

        return ans
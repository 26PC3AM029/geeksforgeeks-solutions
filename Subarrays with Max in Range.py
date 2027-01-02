class Solution:
    def countSubarrays(self, arr, l, r):
        def count(bound):
            ans = 0
            length = 0

            for num in arr:
                if num <= bound:
                    length += 1
                    ans += length
                else:
                    length = 0

            return ans

        return count(r) - count(l - 1)
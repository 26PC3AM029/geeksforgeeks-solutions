from bisect import bisect_right

class Solution:
    def minDecreasingSub(self, arr):
        tails = []

        for x in arr:
            pos = bisect_right(tails, x)

            if pos == len(tails):
                tails.append(x)
            else:
                tails[pos] = x

        return len(tails)
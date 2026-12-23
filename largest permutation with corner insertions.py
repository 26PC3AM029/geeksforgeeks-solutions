
from collections import deque

class Solution:
    def largestPermutation(self, arr):
        result = deque()

        first = None
        next_diff = None

        for x in arr:
            if not result:
                result.append(x)
                first = x

            elif x > first:
                result.appendleft(x)
                next_diff = first
                first = x

            elif x == first:
                if next_diff is not None and first > next_diff:
                    result.appendleft(x)
                else:
                    result.append(x)

            else:
                result.append(x)
                if next_diff is None:
                    next_diff = x

        return list(result)

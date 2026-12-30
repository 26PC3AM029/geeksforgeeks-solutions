
class Solution:
    def minTime(self, times):
        times.sort()
        total = 0

        while len(times) > 3:
            a = times[0]
            b = times[1]
            y = times[-2]
            z = times[-1]

            option1 = a + 2 * b + z
            option2 = 2 * a + y + z

            total += min(option1, option2)
            times.pop()
            times.pop()

        if len(times) == 3:
            total += sum(times)

        elif len(times) == 2:
            total += times[1]

        elif len(times) == 1:
            total += times[0]

        return total

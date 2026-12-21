
class Solution:
    def decodeArray(self, pref):
        arr = [pref[0]]

        for i in range(1, len(pref)):
            arr.append(pref[i] - pref[i - 1])

        return arr

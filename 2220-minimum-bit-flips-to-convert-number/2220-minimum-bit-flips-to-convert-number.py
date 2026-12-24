class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        ans = start ^ goal
        arr  = []
        count = 0
        while ans > 0:
            arr.append(ans %2)
            ans //=2
        for i in arr:
            if i == 1:
                count += 1
        return count

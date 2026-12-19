class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        s = arr.copy()
        s.sort()
        rank = []
        d = {}
        for i in range(len(s)):
            if s[i] not in d:
                d[s[i]] = len(d) +1
        # for i in range(len(arr)):
        #     rank.append(d.get(arr[i]))
        for num in arr:
            rank.append(d[num])
        return rank
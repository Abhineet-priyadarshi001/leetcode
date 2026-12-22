class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        count_m = 0
        count_p = 0
        for i in nums:
            if i > 0:
                count_p += 1
            elif i < 0 :
                count_m += 1
        if count_p > count_m:
            return count_p
        return count_m
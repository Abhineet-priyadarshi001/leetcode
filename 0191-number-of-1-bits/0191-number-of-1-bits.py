class Solution:
    def hammingWeight(self, n: int) -> int:
        arr = []
        count = 0
        while n > 0:
            arr.append(n %2)
            n //= 2
        for i in arr:
            if i == 1:
                count += 1
        return count
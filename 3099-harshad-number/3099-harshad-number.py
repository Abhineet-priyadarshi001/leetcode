class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        s = list(map(int , str(x)))
        sum = 0
        for i in s :
            sum += i
        if x % sum == 0:
            return sum
        else:
            return -1
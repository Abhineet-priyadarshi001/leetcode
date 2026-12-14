class Solution:
    def isPalindrome(self, x: int) -> bool:
        n =x
        if x < 0:
            return False
        else:
            reversed = 0
            while n!=0:
                
                digit = n %10
                reversed = reversed * 10 + digit
                n //=10
            if x == reversed:
                return True
            else:
                return False
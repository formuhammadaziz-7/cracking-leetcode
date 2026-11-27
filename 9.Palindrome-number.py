class Solution:
    def isPalindrome(self, x: int) -> bool:
        # return str(x) == str(x)[::-1]

        if x < 0:
            return False

        original = x
        start = 0

        while x > 0:
            digit = x % 10
            start = start * 10 + digit
            x = x // 10
        
        return original == start
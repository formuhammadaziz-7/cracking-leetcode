class Solution:
    def isPalindrome(self, s: str) -> bool:
        summa = ""
        for letter in s:
            if letter.isalnum():
                summa += letter.lower()
            else:
                continue

        return summa == summa[::-1]
        
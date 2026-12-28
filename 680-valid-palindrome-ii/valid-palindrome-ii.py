class Solution:
    def checkPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1

        while l < r:
            if s[l] != s[r]:
                return False

            l += 1
            r -= 1
        
        return True

    def validPalindrome(self, s: str) -> bool:

        l = 0
        r = len(s) - 1

        while l < r:
            if s[l] != s[r]:
                if not self.checkPalindrome(s[:l] + s[l + 1:]) and not self.checkPalindrome(s[:r] + s[r + 1:]):
                    return False
                return True
            l += 1
            r -= 1


        return True

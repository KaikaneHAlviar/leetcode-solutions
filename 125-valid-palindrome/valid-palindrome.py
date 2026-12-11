class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_text = ''

        for c in s:
            if c.isalpha() or c.isnumeric():
                clean_text = clean_text + c
        clean_text = clean_text.lower()
        
        l = 0
        r = len(clean_text) - 1

        while l < r:
            if clean_text[l] != clean_text[r]:
                return False
            l += 1
            r -= 1
            print(l, r)
            
        return True
        
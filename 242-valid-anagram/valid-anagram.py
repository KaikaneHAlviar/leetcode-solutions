class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False

        frequencies = {}

        # Frequency dict
        for c in s:
            frequencies[c] = frequencies.get(c, 0) + 1

        # For each letter in t, remove from frequency
        for c in t:
            if c not in frequencies or frequencies[c] < 1:
                return False
            
            frequencies[c] = frequencies[c] - 1
        
        return True

        

        
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False

        for i, c in enumerate(s):
            if c not in t:
                return False

            s = s.replace(c, "", 1)
            t = t.replace(c, "", 1)

        return True
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False

        # Add one letter from s to list, check if letter exists in t
        # Quit early if none found,


        letters = list(s)
        match = list(t)

        for i in range(len(letters)):
            letter = letters.pop()
            if letter in match:
                match.remove(letter)
            else:
                return False

        return True
        
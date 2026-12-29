class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        p1, p2= 0, 0
        result = ''

        for i in range(max(len(word1), len(word2))):
            if p1 == len(word1) and p2 != len(word2):
                result = result + word2[p2:]
                break
            elif p2 == len(word2) and p1 != len(word1):
                result = result + word1[p1:]
                break
            
            result = result + word1[p1] + word2[p2]
            p1, p2 = p1 + 1, p2 + 1
        
        return result
        
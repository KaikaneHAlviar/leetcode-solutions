class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        # pointers 1 and 2 for word1 and word2
        p1 = 0
        p2 = 0
        result = ''
        maxLen = max(len(word1), len(word2))

        for i in range(maxLen):
            if p1 == len(word1) and p2 != len(word2):
                result = result + word2[p2:]
                break
            elif p2 == len(word2) and p1 != len(word1):
                result = result + word1[p1:]
                break
            
            result = result + word1[p1]
            result = result + word2[p2]
            p1 += 1
            p2 += 1
        
        return result
        
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        result = ''

        for i, c in enumerate(min(strs, key=len)):
            # if all strings have same char at nth index, append to result. If not, return result
            if all(word[i] == c for word in strs):
                result += c
            else:
                break
        
        return result
            
        

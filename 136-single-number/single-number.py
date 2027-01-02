class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        freq = {}
        
        for x in nums:
            freq[x] = freq.get(x, 0) + 1
        
        return sorted(freq, key = freq.get)[0]
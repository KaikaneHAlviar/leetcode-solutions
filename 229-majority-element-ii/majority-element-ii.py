class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        
        freq = {}

        for x in nums:
            freq[x] = freq.get(x, 0) + 1
            
        print(freq)
        print(len(nums) / 3)
        return [x for x in freq if freq[x] > (len(nums) / 3)]
class Solution:
    def majorityElement(self, nums: list[int]) -> int:

        freq = {}

        for x in nums:
            freq[x] = freq.get(x, 0) + 1
            if freq[x] > (len(nums) / 2):
                return x

        
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = []
        prefix = [1] * len(nums)
        suffix = list(prefix)

        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] * nums[i - 1]

        for i in reversed(range(len(nums) - 1)):
            suffix[i] = suffix[i + 1] * nums[i + 1]
        
        for i in range(len(nums)):
            result.append(prefix[i] * suffix[i])
        
        return result
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = []
        n = len(nums)
        prefix = [1] * n
        suffix = list(prefix)

        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]

        for i in reversed(range(n - 1)):
            suffix[i] = suffix[i + 1] * nums[i + 1]
        
        print(prefix)
        print(suffix)
        
        for i in range(n):
            result.append(prefix[i] * suffix[i])
        
        return result
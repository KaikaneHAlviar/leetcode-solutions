class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = [[0] for _ in range(len(nums))]

        prefix, suffix = [0] * (len(nums) - 1), [0] * (len(nums) - 1)

        for i in range(len(nums) - 1):
            if i == 0:
                prefix[i] = nums[i]
            else:
                prefix[i] = prefix[i - 1] * nums[i]

        for i in reversed(range(1, len(nums))):
            if i == len(nums) - 1:
                suffix[i - 1] = nums[i]
                print(suffix)
            else:
                suffix[i- 1] = suffix[i] * nums[i]

        result[0] = suffix[0]
        result[len(result) - 1] = prefix[len(prefix) - 1]
        for i in range(1, len(nums) - 1):
            result[i] = prefix[i - 1] * suffix[i]
        
        return result
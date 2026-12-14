class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = [[0] for _ in range(len(nums))]

        prefix = [nums[0]]
        for i in range(1, len(nums) - 1):
            prefix.append(prefix[i - 1] * nums[i])

        print(prefix)

        suffix = [nums[len(nums) - 1]]
        for i in range(len(nums) - 2, 0, -1):
            suffix.append(suffix[len(suffix) - 1] * nums[i])
        suffix.reverse()

        print(suffix)

        result[0] = suffix[0]
        result[len(result) - 1] = prefix[len(prefix) - 1]
        for i in range(len(nums) - 2):
            print('index:', i)
            print('prefix:', prefix[i])
            print('suffix:', suffix[i + 1])
            result[i + 1] = prefix[i] * suffix[i + 1]
        
        return result
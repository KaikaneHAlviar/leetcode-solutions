class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        numbers = {}

        for i, x in enumerate(nums):
            numbers[x] = i

        for i in range(len(nums)):

            check = target - nums[i]

            if check in numbers and i != numbers.get(check):
                return [i, numbers.get(check)]
            

        



    

        
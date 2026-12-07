class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        numbers = {}

        for i, x in enumerate(nums):
            difference = target - nums[i]
            check = numbers.get(difference, -1)

            if difference in numbers and i != check:
                return [i, check]

            numbers[x] = i
            

        



    

        
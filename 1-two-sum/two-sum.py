class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        numbers = {}

        for i, x in enumerate(nums):
            difference = target - x

            if difference in numbers:
                return [i, numbers.get(difference)]

            numbers[x] = i
            

        



    

        
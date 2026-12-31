class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        numbers = {}

        for i, x in enumerate(nums):
            difference = target - x

            if difference in numbers:
                return sorted([i + 1, numbers.get(difference) + 1])

            numbers[x] = i
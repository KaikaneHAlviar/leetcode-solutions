class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:

        frequencies = {}

        for x in nums:
            frequencies[x] = frequencies.get(x, 0) + 1

        result = []

        for x in range(min(nums), max(nums) + 1):
            result.extend([x] * frequencies.get(x, 0))

        return result
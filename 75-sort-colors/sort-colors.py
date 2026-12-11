class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        frequencies = {}

        for x in nums:
            frequencies[x] = frequencies.get(x, 0) + 1

        index = 0
        for x in range(0, 3):
            nums[index:index + frequencies.get(x,0)] = [x] * frequencies.get(x, 0)
            index += frequencies.get(x,0)
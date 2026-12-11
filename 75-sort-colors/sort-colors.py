class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        frequencies = {}

        for x in nums:
            frequencies[x] = frequencies.get(x, 0) + 1
        
        print(frequencies)

        index = 0
        for x in range(0, 3):
            u_bound = index + frequencies.get(x,0)
            print('index:', index, 'freq:', frequencies.get(x,0))
            nums[index:u_bound] =  [x] * frequencies.get(x, 0)
            index += frequencies.get(x,0)
            print(index)
            print(nums)
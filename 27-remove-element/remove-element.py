class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0

        for i in range(len(nums)):
            if val in nums:
                nums.remove(val)
                nums.append('_')
            else:
                k += 1

        return k
        
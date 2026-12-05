class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
        # Method 1
        # Create a set to remove duplicates
        # Search .count for each value in set

        # Method 2
        # Sort Array
        # O(n) max -> If any nums[i] == nums[i+1], return true. Otherwise return false
        nums.sort()
        for i in range(len(nums)- 1):
            if nums[i] == nums[i + 1]:
                return True

        return False
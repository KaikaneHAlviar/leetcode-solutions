class Solution:
    # if n-1 doesn't exist in the set, its the start of a sequence
    # check the set for n+1. If exists, check for n+2, and so on until it doesn't exist
    # count the recursive checks for n+1, n+2, n+m. Largest count of recursive checks if our output

    def longestConsecutive(self, nums: list[int]) -> int:
        result = 0
        seen = set(nums)

        for x in seen:
            if x - 1 not in seen:
                count = 1

                while x + count in seen:
                    count += 1


                if count > result:
                    result = count
        
        return result
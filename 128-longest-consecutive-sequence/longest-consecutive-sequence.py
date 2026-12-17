class Solution:

    def recursiveCheck(self, val: int, count: int, seen: set[int]) -> int:
        if val + 1 in seen:
            return self.recursiveCheck(val + 1, count + 1, seen)
        else:
            return count

    def longestConsecutive(self, nums: list[int]) -> int:
        ''' result = 0 '''
        seen = set(nums)

        # if n-1 doesn't exist in the set, its the start of a sequence
        # check the set for n+1. If exists, check for n+2, and so on until it doesn't exist
        # count the recursive checks for n+1, n+2, n+m. Largest count of recursive checks if our output
        return max((self.recursiveCheck(x,1,seen) for x in seen if x - 1 not in seen), default = 0)

        '''
        for x in seen:
            if x - 1 not in seen:
                count = self.recursiveCheck(x, 1, seen)

                if count > result:
                    result = count
        
        return result
        '''

    
    



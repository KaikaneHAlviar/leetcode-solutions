class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        prefix = {0: 1}
        sum = 0

        for x in nums:
            sum += x

            count += prefix.get(sum - k, 0)

            prefix[sum] = prefix.get(sum, 0) + 1
        
        return count
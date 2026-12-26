class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # define three variables: a prefix table, the number of times we've seen sum = k, and keep track of running sum
        result = 0
        running_sum = 0
        prefix_sum = {0:1}

        # for each x add the total to sum, increment count only if sum - k exists, and add the running sum to the prefix list.
        for x in nums:
            running_sum += x
            result += prefix_sum.get(running_sum - k, 0)
            prefix_sum[running_sum] = prefix_sum.get(running_sum, 0) + 1

        return result
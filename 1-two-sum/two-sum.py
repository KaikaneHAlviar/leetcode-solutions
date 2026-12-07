class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        # Given a list of numbers to find x + y = z, y can only be a single possible integer
        # Convert nums to dict (O(n)). Then, search in dict for y = (n - x). If y exists, we have answer.
        result = []
        numbers = {}

        for i, x in enumerate(nums):
            numbers[x] = i

        print('numbers:', numbers)

        for i in range(len(nums)):

            print('nums[i]:', nums[i])
            check = target - nums[i]
            # check is the difference between current # and target
            # check must be different than nums[i] AND exist in numbers
            # if yes, append and return
            if check in numbers and i != numbers.get(check):
                result.append(i)
                result.append(numbers.get(check))
                return result
            

        



    

        
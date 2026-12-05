class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:

        ans = []
        ans.extend(nums)
        ans.extend(nums)
        print(ans)
        return ans
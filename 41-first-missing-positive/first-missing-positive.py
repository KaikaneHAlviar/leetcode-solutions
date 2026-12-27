class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:

        # filter then sort so only positive integers exist
        # check if n + 1 exists, where n is integer at i index

        pos = [x for x in nums if x > 0]
        pos.sort()
        print(pos)
        if 1 not in pos:
            return 1
        # can we return n - 1, where in is the smallest integer in pos
        if pos[0] - 1 > 0:
            x = pos[0] - 1
            while x  > 1:
                x -= 1
            print('Return x')
            return x

        # search for numbers in-between
        for i in range(len(pos) - 1):
            if pos[i] + 1 != pos[i + 1] and pos[i] != pos[i + 1]:
                print('Returned', pos[i] + 1, pos[i + 1])
                print('Return range')
                return pos[i] + 1
        
        # no numbers in between? return m + 1, where m is largest integer in pos
        print('Return last')
        return pos[len(pos) - 1] + 1

        
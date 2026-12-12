class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        freq = {}

        for x in nums:
            freq[x] = freq.get(x, 0) + 1
        
        print(freq)

        # Sort keys by their value in descending order, return first k elements
        return sorted(freq, key = freq.get, reverse = True)[0:k]

        
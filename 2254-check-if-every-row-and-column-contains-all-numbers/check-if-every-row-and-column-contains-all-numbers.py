class Solution:
    def checkValid(self, matrix: list[list[int]]) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        freq = {}

        # Consider rows
        for row in range(rows):
            for col in range(cols):
                if matrix[row][col] == '.':
                    continue

                temp = freq.get(matrix[row][col], 0)

                if temp > 0:
                    print('Fail on row')
                    return False
                freq[matrix[row][col]] = temp + 1
            freq.clear()

        # Consider Columns
        for col in range(cols):
            for row in range(rows):
                if matrix[row][col] == '.':
                    continue

                temp = freq.get(matrix[row][col], 0)

                if temp > 0:
                    print('Fail on col')
                    return False
                freq[matrix[row][col]] = temp + 1
            freq.clear()


        return True
class NumMatrix:

    def __init__(self, matrix: list[list[int]]):
        
        rows = len(matrix)
        cols = len(matrix[0])
        prefix = [[0] * cols for _ in range(rows)]

        for row in range(rows):
            for col in range(cols):
                prefix[row][col] = matrix[row][col]

                # add above row if exists
                if row > 0:
                    prefix[row][col] += prefix[row - 1][col]

                # add left col if exists
                if col > 0:
                    prefix[row][col] += prefix[row][col -1]

                # delete top-left overlap if it exists
                if row > 0 and col > 0:
                    prefix[row][col] -= prefix[row - 1][col - 1]
            
        self.prefix = prefix

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total = self.prefix[row2][col2]

        if col1 > 0:
            total -= self.prefix[row2][col1 - 1]
        
        if row1 > 0:
            total -= self.prefix[row1 - 1][col2]
        
        if row1 > 0 and col1 > 0:
            total += self.prefix[row1 - 1][col1 - 1]
        
        return total
        



# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)
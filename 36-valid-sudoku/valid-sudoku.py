class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows, cols = len(board), len(board[0])
        freq = {}

        # Consider rows
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == '.':
                    continue

                temp = freq.get(board[row][col], 0)

                if temp > 0:
                    print('Fail on row')
                    return False
                
                freq[board[row][col]] = temp + 1
            freq.clear()

        # Consider Columns
        for col in range(cols):
            for row in range(rows):
                if board[row][col] == '.':
                    continue

                temp = freq.get(board[row][col], 0)

                if temp > 0:
                    print('Fail on col')
                    return False
                
                freq[board[row][col]] = temp + 1
            freq.clear()

        # Consier Grids
        for i in range(0, 9, 3):
            for j in range(0 , 9, 3):
                for row in range(i, i + 3):
                    for col in range(j, j + 3):

                        if board[row][col] == '.':
                            continue

                        temp = freq.get(board[row][col], 0)
                        if temp > 0:
                            print('Fail on grid')
                            return False

                        freq[board[row][col]] = temp + 1
                    
                freq.clear()


        return True
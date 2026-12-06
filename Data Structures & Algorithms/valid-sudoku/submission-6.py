class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board: # row checking
            inList = []
            for i in range(len(row)):
                if row[i] == ".":
                    continue
                elif row[i] in inList:
                    return False
                else:
                    inList.append(row[i])

        for column in range(len(board)): # column checking
            inList = []
            for i in range(len(board)):
                if board[i][column] == ".":
                    continue
                if board[i][column] in inList:
                    return False
                else: 
                    inList.append(board[i][column])

        for row_start in range(0, 9, 3):
            for col_start in range(0, 9, 3):
                inList = []
                for row in range(row_start, row_start + 3):
                    for column in range(col_start, col_start + 3):
                        if board[row][column] == ".":
                            continue
                        if board[row][column] in inList:
                            return False
                        else: 
                            inList.append(board[row][column])
        return True
        

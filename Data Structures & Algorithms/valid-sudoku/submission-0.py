class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check all rows/cols
        for i in range(len(board)):
            cols = set()
            rows = set()
            for j in range(len(board[i])):
                if board[i][j] != ".":
                    if board[i][j] in rows:
                        return False
                    rows.add(board[i][j])
                if board[j][i] != ".":
                    if board[j][i] in cols:
                        return False
                    cols.add(board[j][i])
        # check the 3x3 sub-squares
        # since we know the board is always 9x9, we can just use 3 per row/col
        # if the board size is unknown, we can just calculate it
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                square = set()
                for r in range(i, i + 3):
                    for c in range(j, j + 3):
                        val = board[r][c]
                        if val != ".":
                            if val in square:
                                return False
                            square.add(val)
        return True
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        s1, s2 = set(), [set() for _ in range(9)]
        s3 = [set() for _ in range(9)]
        for i in range(9):
            for j in range(9):
                box = ((i//3) * 3) + j//3
                if board[i][j] == '.':
                    continue
                if board[i][j] in s1 or board[i][j] in s2[j] or board[i][j] in s3[box]:
                    return False
                s1.add(board[i][j])
                s2[j].add(board[i][j])
                s3[box].add(board[i][j])
            s1.clear()
        
        return True

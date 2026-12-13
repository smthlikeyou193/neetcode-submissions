class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left, right = 0, len(matrix)*len(matrix[0])-1
        m = len(matrix)
        n = len(matrix[0])
        while left <= right:
            middle = (left + right)//2
            i = middle//n
            j = middle%n
            if matrix[i][j] == target:
                return True
            elif matrix[i][j] > target:
                right = middle-1
            else:
                left = middle + 1
        return False
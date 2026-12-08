class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        for i in range((n+1)//2):
            left, right = i, n-1-i
            top, bottom = i, n-1-i

            for j in range(right-left):
                topLeft = matrix[top][left+j]
                matrix[top][left+j] = matrix[bottom-j][left]
                matrix[bottom-j][left] = matrix[bottom][right-j]
                matrix[bottom][right-j] = matrix[top+j][right]
                matrix[top+j][right] = topLeft
        
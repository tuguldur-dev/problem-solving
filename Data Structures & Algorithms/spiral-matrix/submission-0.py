class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m, n = len(matrix), len(matrix[0])
        result = [0] * (m * n)
        index = 0
        for i in range((min(m, n)+1)//2):
            left, right = i, n - 1 - i
            top, bottom = i, m - 1 - i
            if left == right:
                for j in range(top, bottom+1):
                    result[index] = matrix[j][left]
                    index += 1
                continue
            if bottom == top:
                for j in range(left, right+1):
                    result[index] = matrix[bottom][j]
                    index += 1
                continue
            for j in range(left, right):
                result[index] = matrix[top][j]
                index += 1
            for j in range(top, bottom):
                result[index] = matrix[j][right]
                index += 1
            for j in range(right, left, -1):
                result[index] = matrix[bottom][j]
                index += 1
            for j in range(bottom, top, -1):
                result[index] = matrix[j][left]
                index += 1
        return result
        
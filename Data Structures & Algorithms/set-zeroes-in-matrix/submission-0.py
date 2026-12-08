class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        v, h = set(), set()

        for i in range(m):
            for k in range(n):
                if matrix[i][k] == 0:
                    v.add(i)
                    h.add(k)
        for i in v:
            for k in range(n):
                matrix[i][k] = 0
        for i in h:
            for k in range(m):
                matrix[k][i] = 0


        
        
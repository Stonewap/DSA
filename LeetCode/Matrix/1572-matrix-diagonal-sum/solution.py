class Solution(object):
    def diagonalSum(self, mat):
        res = 0
        n = len(mat)
        for i in range(n):
            res +=mat[i][i]
            res +=mat[i][n-1-i]
        if n % 2 != 0:
            res -=mat[n//2][n//2]
        return res
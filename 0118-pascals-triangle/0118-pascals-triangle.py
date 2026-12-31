class Solution:
    def generate(self, numRows):
        res = [[1]]
        for _ in range(numRows - 1):
            r = res[-1]
            res.append([1] + [a + b for a, b in zip(r, r[1:])] + [1])
        return res

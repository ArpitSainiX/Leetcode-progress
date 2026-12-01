// LeetCode Solution: Ugly Number Iii
// Submitted: 2026-12-01T16:24:31.062Z
// Language: Python3

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        res = []
        lcm = math.lcm(a,b,c)
        for i in range(1, lcm+1):
            if i % a == 0 or i % b == 0 or i % c == 0:
                res.append(i)
        if len(res) >= n:
            return res[n-1]
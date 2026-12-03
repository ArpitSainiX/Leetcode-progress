// LeetCode Solution: N Th Tribonacci Number
// Submitted: 2026-12-03T15:28:20.600Z
// Language: Python3

class Solution:
    def tribonacci(self, n: int) -> int:
        memo = {}

        def f(i):
            if i == 0:
                return 0
            if i == 1 or i == 2:
                return 1
            if i in memo:
                return memo[i]
            memo[i] =  f(i-1)+f(i-2)+f(i-3)
            return memo[i]
        return f(n)
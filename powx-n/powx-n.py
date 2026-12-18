// LeetCode Solution: Powx N
// Submitted: 2026-12-18T15:47:12.704Z
// Language: Python3

class Solution:
    def myPow(self, x: float, n: int) -> float:
        def helper(exp):
            if exp == 0:
                return 1.0
            if exp == 1:
                return x
            half = helper(exp // 2)

            return half * half if exp % 2 == 0 else half * half * x
        result =  helper(abs(n))
        return 1 / result if n < 0 else result

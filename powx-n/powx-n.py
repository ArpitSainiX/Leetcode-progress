// LeetCode Solution: Powx N
// Submitted: 2026-12-18T15:44:17.562Z
// Language: Python3

class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n < 0:
            x = 1 / x
            n = -n
        
        def helper(exp):
            if exp == 0:
                return 1.0
            if exp == 1:
                return x
            
            half = helper(exp // 2)
            if exp % 2 == 0:
                return half * half
            else:
                return half*half*x
        return helper(n)
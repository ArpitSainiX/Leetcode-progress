// LeetCode Solution: Powx N
// Submitted: 2026-12-18T15:39:58.635Z
// Language: Python3

class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n < 0:
            x = 1 / x
            n = -n
        
        def f(x,n):
            if n == 0:
                return 1.0
            if n == 1:
                return x
            
            half = f(x, n // 2)

            if n % 2 == 0:
                return half*half
            else:
                return half*half*x
        return f(x,n)
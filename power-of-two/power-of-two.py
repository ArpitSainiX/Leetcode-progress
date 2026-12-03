// LeetCode Solution: Power Of Two
// Submitted: 2026-12-03T15:19:50.837Z
// Language: Python3

class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n == 1:
            return True
        if n == 0 or n < 0:
            return False
        
        while n != 1 and n % 2 == 0:
            n = n//2
            if n == 1:
                return True
        return False
        # def f(i):
        #     if i == 1:
        #         return True
        #     if i <= 0:
        #         return False
        #     if i % 2 != 0:
        #         return False
        #     return f(i//2)
        # return f(n)

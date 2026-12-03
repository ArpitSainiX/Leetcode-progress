// LeetCode Solution: Power Of Three
// Submitted: 2026-12-03T15:32:43.020Z
// Language: Python3

class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n <= 0:
            return False
        while n > 0:
            if n == 1:
                return True
            if n % 3 != 0:
                break
            n = n // 3
        return False









        # def helper(x):
        #     if x == 1:
        #         return True
        #     if x <= 0 or x % 3 != 0:
        #         return False
        #     return helper(x // 3)
        # return helper(n)
    
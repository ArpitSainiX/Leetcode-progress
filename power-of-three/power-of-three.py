// LeetCode Solution: Power Of Three
// Submitted: 2026-12-03T15:29:36.622Z
// Language: Python3

class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        def helper(x):
            if x == 1:
                return True
            if x <= 0 or x % 3 != 0:
                return False
            return helper(x // 3)
        return helper(n)
    
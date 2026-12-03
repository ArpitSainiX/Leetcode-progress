// LeetCode Solution: Power Of Two
// Submitted: 2026-12-03T15:17:54.562Z
// Language: Python3

class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        def f(i):
            if i == 1:
                return True
            if i <= 0:
                return False
            if i % 2 != 0:
                return False
            return f(i//2)
        return f(n)

// LeetCode Solution: Power Of Four
// Submitted: 2026-12-02T17:08:59.056Z
// Language: Python3

class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        def f(i):
            if i == 0:
                return False
            if i == 1:
                return True
            if n % 4 == 0:
                return f(i//4)
            return False
        return f(n)
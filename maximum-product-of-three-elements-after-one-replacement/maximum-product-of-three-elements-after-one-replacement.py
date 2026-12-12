// LeetCode Solution: Maximum Product Of Three Elements After One Replacement
// Submitted: 2026-12-12T13:18:36.564Z
// Language: Python3

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        f,s = 0,0

        for el in nums:
            num = abs(el)

            if num > f:
                s = f
                f = num
            elif num > s:
                s = num
        return f * s * 100000
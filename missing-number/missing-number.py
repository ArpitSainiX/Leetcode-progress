// LeetCode Solution: Missing Number
// Submitted: 2026-12-29T15:45:45.635Z
// Language: Python3

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        for i in range(min(nums), len(nums)+1):
            if i not in nums:
                return i
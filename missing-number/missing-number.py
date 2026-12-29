// LeetCode Solution: Missing Number
// Submitted: 2026-12-29T15:46:12.451Z
// Language: Python3

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 0
        for i in range(min(nums), len(nums)+1):
            if i not in nums:
                return i
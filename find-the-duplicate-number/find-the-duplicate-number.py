// LeetCode Solution: Find The Duplicate Number
// Submitted: 2026-12-23T09:30:17.048Z
// Language: Python3

class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        seen = {}

        for i in range(len(nums)):
            if nums[i] in seen:
                return nums[i]
            else:
                seen[nums[i]] = i
        
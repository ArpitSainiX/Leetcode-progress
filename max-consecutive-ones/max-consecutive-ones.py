// LeetCode Solution: Max Consecutive Ones
// Submitted: 2026-12-29T15:36:18.078Z
// Language: Python3

class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res, count = 0, 0

        for i in range(len(nums)):
            if nums[i] == 0:
                count = 0
            else:
                count += 1
            res = max(res, count)
        return res
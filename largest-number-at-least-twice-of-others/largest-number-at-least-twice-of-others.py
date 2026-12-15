// LeetCode Solution: Largest Number At Least Twice Of Others
// Submitted: 2026-12-15T16:05:31.069Z
// Language: Python3

class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        max_num = max(nums)
        for i in range(len(nums)):
            if nums[i] != max_num and (nums[i]*2) > max_num:
                return -1
        return nums.index(max_num)
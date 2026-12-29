// LeetCode Solution: Missing Number
// Submitted: 2026-12-29T15:56:13.390Z
// Language: Python3

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        s = (n*(n+1))//2
        return s - sum(nums)
        # for i in range(0, len(nums)+1):
        #     if i not in nums:
        #         return i
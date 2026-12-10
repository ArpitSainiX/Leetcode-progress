// LeetCode Solution: Replace Elements In An Array
// Submitted: 2026-12-10T15:52:54.137Z
// Language: Python3

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = len(nums)
        m = len(operations)

        for i in range(m):
            if operations[i][0] in nums:
                index = nums.index(operations[i][0])
                nums[index] = operations[i][1]
        return nums
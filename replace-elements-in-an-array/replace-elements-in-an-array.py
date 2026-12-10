// LeetCode Solution: Replace Elements In An Array
// Submitted: 2026-12-10T15:56:09.559Z
// Language: Python3

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # n = len(nums)
        # m = len(operations)

        # for i in range(m):
        #     if operations[i][0] in nums:
        #         index = nums.index(operations[i][0])
        #         nums[index] = operations[i][1]
        # return nums



        pos = {value: i for i, value in enumerate(nums)}

        for old, new in operations:
            i = pos.pop(old)
            nums[i] = new
            pos[new] = i
        return nums
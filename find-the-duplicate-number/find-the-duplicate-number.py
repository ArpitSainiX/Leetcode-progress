// LeetCode Solution: Find The Duplicate Number
// Submitted: 2026-12-23T09:31:47.646Z
// Language: Python3

class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        nums.sort()
        l,r = 0, 1
        while l < r and r < len(nums):
            if nums[l] == nums[r]:
                return nums[l]
            else:
                l += 1
                r += 1





        # seen = {}

        # for i in range(len(nums)):
        #     if nums[i] in seen:
        #         return nums[i]
        #     else:
        #         seen[nums[i]] = i
        
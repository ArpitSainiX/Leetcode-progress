// LeetCode Solution: Two Sum Ii Input Array Is Sorted
// Submitted: 2026-12-14T16:14:44.544Z
// Language: Python3

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        l,r = 0,len(nums)-1

        while l < r:
            if nums[l] + nums[r] == target:
                return [l+1,r+1]
            elif nums[l] + nums[r] > target:
                r -= 1
            else:
                l += 1
        
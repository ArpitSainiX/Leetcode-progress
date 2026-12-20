// LeetCode Solution: Sum Of Subarray Ranges
// Submitted: 2026-12-20T12:42:26.158Z
// Language: Python3

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        subarrRange = []
        for i in range(len(nums)):
            for j in range(i, len(nums)):
                subarr = nums[i:j+1]
                elem = max(subarr) - min(subarr)
                subarrRange.append(elem)
        return sum(subarrRange)
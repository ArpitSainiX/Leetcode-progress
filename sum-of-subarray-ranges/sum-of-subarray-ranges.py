// LeetCode Solution: Sum Of Subarray Ranges
// Submitted: 2026-12-20T12:51:59.350Z
// Language: Python3

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        for i in range(len(nums)):
            lo = hi = nums[i]
            for j in range(i, len(nums)):
                lo = min(lo, nums[j])
                hi  = max(hi, nums[j])
                total += hi - lo
        return total 












        # subarrRange = []
        # for i in range(len(nums)):
        #     for j in range(i, len(nums)):
        #         subarr = nums[i:j+1]
        #         elem = max(subarr) - min(subarr)
        #         subarrRange.append(elem)
        # return sum(subarrRange)
// LeetCode Solution: Third Maximum Number
// Submitted: 2026-12-28T11:03:20.173Z
// Language: Python3

class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        s = set(nums)
        return sorted(s)[-3] if len(s) >= 3 else max(s)

        # set01 = set(nums)
        # arr = list(set01)
        # arr.sort(reverse=True)
        # if len(arr) < 3:
        #     return max(arr)
        # else:
        #     return arr[2]

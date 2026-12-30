// LeetCode Solution: Kth Distinct String In An Array
// Submitted: 2026-12-30T13:20:53.249Z
// Language: Python3

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        ans = []

        seen = {}
        for el in arr:
            if el in seen:
                seen[el] += 1
            else:
                seen[el] = 1
        for key, value in seen.items():
            if value == 1:
                ans.append(key)
        

        if len(ans) < k:
            return ""
        else:
            return ans[k-1]
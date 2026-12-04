// LeetCode Solution: First Matching Character From Both Ends
// Submitted: 2026-12-04T16:45:15.875Z
// Language: Python3

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        res = []
        l,r = 0, len(s)-1

        while l <= r:
            if s[l] == s[r]:
                res.append(l)
                l += 1
                r -= 1
            l += 1
            r -= 1
        if len(res) == 0:
            return -1
        return min(res)
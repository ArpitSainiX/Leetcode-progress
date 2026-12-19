// LeetCode Solution: Check If String Is A Prefix Of Array
// Submitted: 2026-12-19T11:04:20.278Z
// Language: Python3

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        new_s = "".join(words)
        l1, l2 = 0, 0

        while l1 < len(s) and l2 < len(new_s):
            if s[l1] != new_s[l2]:
                return False
            else:
                l1 += 1
                l2 += 1
        return True
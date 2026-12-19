// LeetCode Solution: Check If String Is A Prefix Of Array
// Submitted: 2026-12-19T11:09:46.126Z
// Language: Python3

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        curr = ""

        for w in words:
            curr += w
            if curr == s:
                return True
            if len(curr) >= len(s):
                return False
        return False
    
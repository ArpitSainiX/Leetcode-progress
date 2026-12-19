// LeetCode Solution: Check If String Is A Prefix Of Array
// Submitted: 2026-12-19T11:11:15.136Z
// Language: Python3

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = ""


        for w in words:
            prefix += w

            if prefix == s:
                return True
            if len(prefix) >= len(s):
                return False
        return False







        # curr = ""

        # for w in words:
        #     curr += w
        #     if curr == s:
        #         return True
        #     if len(curr) >= len(s):
        #         return False
        # return False
    
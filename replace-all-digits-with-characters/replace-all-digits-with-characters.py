// LeetCode Solution: Replace All Digits With Characters
// Submitted: 2026-12-13T08:13:52.343Z
// Language: Python3

class Solution:
    def replaceDigits(self, s: str) -> str:
        l = ""
        val = 0

        for i in s:
            if i.isalpha():
                l += i
                val = ord(i)
            else:
                l += str(chr(val+int(i)))
        return l

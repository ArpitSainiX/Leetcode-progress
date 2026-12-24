// LeetCode Solution: Bulb Switcher
// Submitted: 2026-12-24T15:05:42.139Z
// Language: Python3

class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n == 0:
            return 0
        elif n % 2 == 0:
            return 2
        elif n % 2 != 0:
            return 1
// LeetCode Solution: Traffic Signal Color
// Submitted: 2026-12-27T17:33:01.195Z
// Language: Python3

class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif timer > 30 and timer <= 90:
            return "Red"
        else:
            return "Invalid"
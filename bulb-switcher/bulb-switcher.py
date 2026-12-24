// LeetCode Solution: Bulb Switcher
// Submitted: 2026-12-24T15:16:23.611Z
// Language: Python3

class Solution:
    def bulbSwitch(self, n: int) -> int:
        # return isqrt(n)
        return int(n **0.5)
        # bul = [0]*(n+1)

        # for r in range(1, n+1):
        #     for i in range(r, n+1, r):
        #         bul[i] = not bul[i]
        # return sum(bul)
// LeetCode Solution: Toggle Light Bulbs
// Submitted: 2026-12-26T06:44:22.330Z
// Language: Python3

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        turn_on = [False]*101

        for b in bulbs:
            turn_on[b] = not turn_on[b]
        
        return [i for i, x in enumerate(turn_on) if x]







        # mp = {}
        # for el in bulbs:
        #     if el in mp:
        #         mp[el] += 1
        #     else:
        #         mp[el] = 1
        # res = []

        # for k, v in mp.items():
        #     if v % 2 != 0:
        #         res.append(k)
        
        # if len(res) == 0:
        #     return []
        # else:
        #     return sorted(res)
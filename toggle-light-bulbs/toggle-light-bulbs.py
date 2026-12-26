// LeetCode Solution: Toggle Light Bulbs
// Submitted: 2026-12-26T06:39:33.263Z
// Language: Python3

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mp = {}
        for el in bulbs:
            if el in mp:
                mp[el] += 1
            else:
                mp[el] = 1
        res = []

        for k, v in mp.items():
            if v == 1:
                res.append(k)
        
        if len(res) == 0:
            return []
        else:
            return sorted(res)
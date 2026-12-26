// LeetCode Solution: Toggle Light Bulbs
// Submitted: 2026-12-26T06:41:46.404Z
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
            if v % 2 != 0:
                res.append(k)
        
        if len(res) == 0:
            return []
        else:
            return sorted(res)
// LeetCode Solution: Super Pow
// Submitted: 2026-12-17T16:18:51.844Z
// Language: Python3

class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        mod = 1337
        res = 1

        for d in b:
            res = (pow(res, 10, mod) * pow(a,d, mod)) % mod
        return res
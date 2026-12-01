// LeetCode Solution: Ugly Number Iii
// Submitted: 2026-12-01T16:34:19.907Z
// Language: Python3

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        #very bad tle
        # res = []
        # lcm = math.lcm(a,b,c)
        # for i in range(1, lcm+1):
        #     if i % a == 0 or i % b == 0 or i % c == 0:
        #         res.append(i)
        # if len(res) >= n:
        #     return res[n-1]

        ab = math.lcm(a,b)
        bc = math.lcm(b,c)
        ac = math.lcm(a,c)
        abc = math.lcm(a,b,c)

        def count(x):
            return (x//a + x//b + x//c - x//ab - x//bc - x//ac + x//abc)
        

        lo, hi = 1, 2*10**9

        while lo < hi:
            mid = (lo + hi) // 2

            if count(mid) >= n:
                hi = mid  #hi(mid) can be the answer so keep it.
            else:
                lo = mid + 1

        return lo
// LeetCode Solution: First Bad Version
// Submitted: 2027-01-01T14:27:03.802Z
// Language: Python3

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l,r = 1, n

        while l < r:
            mid = (l+r)//2

            if isBadVersion(mid):
                r = mid
            else:
                l = mid + 1
        return l


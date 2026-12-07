// LeetCode Solution: Minimum Number Of Food Buckets To Feed The Hamsters
// Submitted: 2026-12-07T16:21:49.843Z
// Language: Python3

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        # if 'HHH' in f'H{hamsters}H':
        #     return -1
        # return hamsters.count('H') - hamsters.count('H.H')

        return (
            -1
            if "HHH" in hamsters
            or hamsters.endswith("HH")
            or hamsters.startswith("HH")
            or hamsters == "H"
            else hamsters.count("H") - hamsters.count("H.H")
        )
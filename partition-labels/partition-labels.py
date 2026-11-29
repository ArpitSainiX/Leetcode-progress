// LeetCode Solution: Partition Labels
// Submitted: 2026-11-29T14:55:04.802Z
// Language: Python3

class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        l_occur = {}

        for i, char in enumerate(s):
            l_occur[char] = i
        

        start = 0
        end = 0
        result = []

        for i, char in enumerate(s):
            end = max(end, l_occur[char])

            if i == end:
                result.append(end-start+1)
                start = i + 1
        return result
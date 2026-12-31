// LeetCode Solution: Find Center Of Star Graph
// Submitted: 2026-12-31T17:37:15.066Z
// Language: Python3

class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]
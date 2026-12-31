// LeetCode Solution: Find Center Of Star Graph
// Submitted: 2026-12-31T16:23:49.403Z
// Language: Python3

class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]
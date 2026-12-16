// LeetCode Solution: Longest Substring With At Least K Repeating Characters
// Submitted: 2026-12-16T16:50:28.450Z
// Language: Python3

class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        def helper(l,r): 
            if (r-l+1) < k: #it is the base case if the remaining length of string less than k.
                return 0
            
            freq = {}

            for i in range(l, r+1):
                if s[i] in freq:
                    freq[s[i]] += 1
                else:
                    freq[s[i]] = 1
            
            for i in range(l, r+1):
                if freq[s[i]] < k:
                    left = helper(l, i-1)
                    right = helper(i+1, r)
                    return max(left, right)
            return (r-l+1)
        return helper(0, len(s)-1)
// LeetCode Solution: Resulting String After Adjacent Removals
// Submitted: 2026-12-05T10:39:08.989Z
// Language: Python3

class Solution:
    def resultingString(self, s: str) -> str:
        st = []


        for ch in s:
            if st:
                d = abs(ord(st[-1]) - ord(ch))
                if d == 1 or d == 25:
                    st.pop()
                    continue
            st.append(ch)
        return "".join(st)
// LeetCode Solution: Second Largest Digit In A String
// Submitted: 2027-01-02T06:54:04.671Z
// Language: Python3

class Solution:
    def secondHighest(self, s: str) -> int:
        nums = "1234567890"
        new_num = []
        
        for el in s:
            if el in nums:
                if int(el) in new_num:
                    continue
                new_num.append(int(el))
        l,r = 0, 1
        if len(new_num) >= 2:
            if new_num[r] > new_num[l]:
                return new_num[r]
        return -1
        
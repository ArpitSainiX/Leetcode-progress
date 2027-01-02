// LeetCode Solution: Second Largest Digit In A String
// Submitted: 2027-01-02T07:30:57.469Z
// Language: Python3

class Solution:
    def secondHighest(self, s: str) -> int:
        nums = "0123456789"
        new_nums = []

        for el in s:
            if el in nums:
                if int(el) not in new_nums:
                    new_nums.append(int(el))
        
        if len(new_nums) <= 1:
            return -1
        new_nums.sort(reverse=True)
        return new_nums[1]
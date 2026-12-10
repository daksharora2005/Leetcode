class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        mv=0
        c=0
        for i in nums:
            c+=i
            mv=min(c,mv)
        return 1-mv
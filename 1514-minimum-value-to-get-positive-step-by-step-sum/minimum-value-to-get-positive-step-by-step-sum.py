class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        mv=0
        c=0
        for i in nums:
            c+=i
            mv=min(c,mv)
        if mv<1:
            return (mv*-1)+1
        else:
            return 1


        
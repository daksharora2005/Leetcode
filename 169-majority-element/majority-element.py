class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        c = 1
        element = nums[0]
        for i in nums[1:]:
            if element == i:
                c+=1
            else:
                c-=1
            if c==0:
                element = i
                c =1
        return element


        
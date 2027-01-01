class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cur=nums[0]
        m=nums[0]
        for i in nums[1:]:
            cur=max(i,cur+i)
            m=max(m,cur)
        return m
        
class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        presum=0
        count=[0]*k
        count[0]=1
        n=len(nums)
        res=0
        for i in range(n):
            presum+=nums[i]
            r = presum%k
            res+=count[r]
            count[r]+=1
        return res



        
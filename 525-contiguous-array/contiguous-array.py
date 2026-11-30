class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        d={0:-1}
        cur=0
        max_sub=0
        for i,num in enumerate(nums):
            cur+=1 if num==1 else -1
            if cur==0:
                max_sub=i+1
            if cur not in d:
                d[cur]=i
            else:
                max_sub=max(max_sub,i-d[cur])
        return max_sub
class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        ct1,ct2=0,0
        n1,n2=None,None
        for n in nums:
            if n==n1:
                ct1+=1
            elif n==n2:
                ct2+=1
            elif ct1==0:
                n1=n
                ct1=1
            elif ct2==0:
                n2=n
                ct2=1
            else:
                ct1-=1
                ct2-=1
        ans=[]
        for i in (n1,n2):
            if nums.count(i)>len(nums)//3:
                ans.append(i)
        return ans
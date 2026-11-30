class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        d={0:-1}
        c=0
        m=0
        for i,n in enumerate(nums):
            if n==1:
                c+=1
            else:
                c-=1
            if c==0:
                m=i+1
            if c in d:
                l=i-d[c]
                if m<l:
                    m=l
            else:
                d[c]=i
        return m
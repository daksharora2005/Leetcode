class Solution:
    def longestWPI(self, hours: list[int]) -> int:
        cur=0
        max_sub=0
        d={0:-1}
        for i,num in enumerate(hours):
            if num>8:
                cur+=1
            else:
                cur-=1
            if cur>0:
                max_sub=max(max_sub,i+1)
            elif cur-1 in d:
                max_sub=max(max_sub,i-d[cur-1])
            if cur not in d:
                d[cur]=i
        return max_sub
        
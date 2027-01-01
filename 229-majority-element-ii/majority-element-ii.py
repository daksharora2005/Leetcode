class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        c = Counter(nums)
        ans=[]
        for i in c.keys() :
            if c[i] > len(nums)//3:
                ans.append(i)
        return ans        

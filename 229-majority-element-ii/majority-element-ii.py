class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n=len(nums)
        if n<3:
            return list(set(nums))
        nums.sort()
        ans=[]
        ct=1
        for i in range(1,n):
            if nums[i]==nums[i-1]:
                ct+=1
            else:
                if ct>n//3:
                    ans.append(nums[i-1])
                ct=1
        if ct>n//3:
            ans.append(nums[i-1])
        return ans

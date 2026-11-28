class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d={0:1}
        sums=0
        c=0
        for num in nums:
            sums+=num
            req=sums-k
            c+=d.get(req,0)
            d[sums]=d.get(sums,0)+1
        return c
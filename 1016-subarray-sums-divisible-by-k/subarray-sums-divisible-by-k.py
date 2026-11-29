class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        freq={0:1}
        sums=0
        count=0
        for num in nums:
            sums+=num
            req= sums % k
            count+=freq.get(req,0)
            freq[req]=freq.get(req,0)+1
        return count

        
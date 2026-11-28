class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        dict_sums={0:1}
        current_sum=0
        count=0
        for num in nums:
            current_sum+=num
            required=current_sum-k
            count+=dict_sums.get(required,0)
            dict_sums[current_sum]=dict_sums.get(current_sum,0)+1
        return count
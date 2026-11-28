class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        dict_sums={0:1}
        current_sum=0
        count=0
        for num in nums:
            current_sum+=num
            required=current_sum-k
            if required in dict_sums:
                count+=dict_sums[required]
            dict_sums[current_sum]=dict_sums.get(current_sum,0)+1
        return count
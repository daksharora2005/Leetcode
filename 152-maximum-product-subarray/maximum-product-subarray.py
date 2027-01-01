class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        res = nums[0]
        cur_max = nums[0]
        cur_min = nums[0]
        for i in nums[1:]:
            if i < 0:
                cur_max, cur_min = cur_min, cur_max
            cur_max = max(i, cur_max * i)
            cur_min = min(i, cur_min * i)
            res = max(res, cur_max)
        return res
        
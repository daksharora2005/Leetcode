class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        d = {0: 1}
        sums = 0
        c = 0
        for num in nums:
            sums += num
            req = sums%k
            c += d.get(req, 0)
            d[req] = d.get(req, 0) + 1

        return c
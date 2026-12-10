class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        m=0
        c=gain[0]
        for i in range(1,len(gain)):
            m=max(c,m)
            c+=gain[i]
        return max(c,m)
        
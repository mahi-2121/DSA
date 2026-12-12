class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        prefix=[0]*(len(gain)+1)
        for i in range(len(prefix)):
            if i==0:
                prefix[i]=0
            else:
                prefix[i]=prefix[i-1]+gain[i-1]
        return max(prefix)
        

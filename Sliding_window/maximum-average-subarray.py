class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
       window_sum=sum(nums[:k])
       max_ave=window_sum
       for i in range(1,len(nums)-k+1):
        window_sum=window_sum-nums[i-1]+nums[i+k-1]
        max_ave=max(max_ave,window_sum)
       return max_ave/k
 

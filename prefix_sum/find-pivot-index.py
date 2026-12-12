class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        prefix=[0]*(len(nums)+1)
        for i in range (len(prefix)):
            if i==0:
                prefix[i]=0
            else:
                prefix[i]=prefix[i-1]+nums[i-1] 
        for i in range(len(nums)):
            left_sum=prefix[i]
            right_sum=prefix[len(nums)]-prefix[i+1]
             
            if left_sum==right_sum:
                return i
        
        return-1

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result=[1]*len(nums)
        prefix=1
        for i in range (len(nums)):
            result[i]=prefix
            prefix*=nums[i]
        subfix=1    
        for i in range (len(nums)-1,-1,-1):
            result[i]*=subfix
            subfix*=nums[i]
        return result
    

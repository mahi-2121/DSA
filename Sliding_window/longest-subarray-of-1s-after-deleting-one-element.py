class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left=0
        count=0
        max_len=0
        for i in range(len(nums)):
            if nums[i]==0:
                count+=1
            while count>1:
                if nums[left]==0:
                    count-=1
                left+=1
            max_len=max(max_len,i-left)
        return max_len
                

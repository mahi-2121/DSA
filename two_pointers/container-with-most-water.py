class Solution:
    def maxArea(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        max_area=0
        while left<right:
             width = right - left
             h = min(height[right], height[left])
             area = width * h
             max_area = max(max_area, area)

             if height[right]>height[left]:
                 left+=1   
             else:
                  right-=1
        return max_area
        
        

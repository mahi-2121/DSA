class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        greatest = max(candies)
        result=[]
        for i in candies:
            if (i + extraCandies >=greatest):
                 result.append(True)
            else:
                result.append(False)
        return result

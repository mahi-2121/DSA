import math
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        common=math.gcd(len(str1),len(str2))
        result=str1[:common]
        if str1==result*(len(str1)//common) and str2== result*(len(str2)//common):
            return result
        return ""

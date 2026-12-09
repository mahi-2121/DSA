class Solution:
    def reverseWords(self, s: str) -> str:
        Result = s.split()
        Result = Result[::-1]
        return " ".join(Result)
        

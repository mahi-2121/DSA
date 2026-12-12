class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq={}
        for i in arr:
            freq[i]=freq.get(i,0)+1
        set1=set(freq.values())
        if len(freq.values())>len(set1):
            return False
        return True

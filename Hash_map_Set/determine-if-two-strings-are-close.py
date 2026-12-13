class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        freq1={}
        freq2={}
        for i in word1:
            freq1[i]=freq1.get(i,0)+1
        for j in word2:
            freq2[j]=freq2.get(j,0)+1
        if sorted(freq1.values())==sorted(freq2.values()) and freq1.keys()==freq2.keys()  :
            return True
        return False
        
        

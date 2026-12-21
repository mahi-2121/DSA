class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        current_string=""
        num=0
        for i in s:
            if i.isdigit():
                num=num*10 + int(i)
            elif i=="[":
                stack.append((current_string,num))
                current_string=""
                num=0
            elif i=="]":
                previous_string,repeat=stack.pop()
                current_string=previous_string + current_string * repeat
            else:
                current_string+=i
        return current_string

        

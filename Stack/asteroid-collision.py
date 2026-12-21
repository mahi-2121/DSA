class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for i in range(len(asteroids)):
            current=asteroids[i]
            destroyed=False
            while stack and stack[-1]>0 and current<0:
                if abs(stack[-1])<abs(current):
                    stack.pop()
                elif abs(stack[-1])==abs(current):
                    stack.pop()
                    destroyed=True
                    break
                else:
                    destroyed=True
                    break
            if not destroyed:
                stack.append(current)
        return stack

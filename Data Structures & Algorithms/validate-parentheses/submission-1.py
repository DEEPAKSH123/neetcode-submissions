class Solution:
    def isValid(self, s: str) -> bool:

        map={"[":"]","{":"}","(":")"}
        stack=[]
        for i in s:
            if i in map:
                stack.append(i)
            else:
                if stack and map[stack[-1]]==i:
                    stack.pop()
                else:
                    return False
        return True if not stack else False
        
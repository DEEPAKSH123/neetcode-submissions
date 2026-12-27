class Solution:
    def simplifyPath(self, path: str) -> str:

        stack=[]
        curPath=""
        path= path + "/"
        for c in path:
            if c=="/":
                
                if curPath=="..":
                    if stack:
                        stack.pop()
                    curPath=""
                elif curPath=="" or curPath==".":
                    curPath=""
                    continue
                else: 
                    stack.append(curPath)
                    curPath=""

            else:
                curPath+=c
        print(stack)
        return "/" + ("/".join(stack))
        
class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        
        visit=set()
        q=deque()
        q.append("0000")
        step=1
        deadend=set(deadends)
        if "0000" in deadend:
            return -1
        while q:

            for i in range(len(q)):
                lockDigit=q.popleft()
                visit.add(lockDigit)

                for i in range(4):
                    ch=lockDigit[i]
                    n1=(int(ch)+1)%10
                    n2=(int(ch)+9)%10
                    new1=lockDigit[:i] + str(n1) +  lockDigit[i+1:]
                    new2=lockDigit[:i] + str(n2) +  lockDigit[i+1:]
                    
                    if new1 not in deadend and new1 not in visit:
                        visit.add(new1)
                        q.append(new1)
                    
                    if new2 not in deadend and new2 not in visit:
                        visit.add(new2)
                        q.append(new2)
                    
                    if new1==target or new2==target:
                        return step

            step+=1
        
        return -1
"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        input=[]
        begin={}
        end={}
        for i in intervals:
            begin[i.start]=begin.get(i.start,0)+1
            end[i.end]=end.get(i.end,0)+1
            input.append(i.start)
            input.append(i.end)
        
        
        count=0
        res=0
        for ele in sorted(set(input)):
            if ele in end:
                count= count - end[ele]
            if ele in begin:
                count= count + begin[ele]
                res=max(res,count)
        return res
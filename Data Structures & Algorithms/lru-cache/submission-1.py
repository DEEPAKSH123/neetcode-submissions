class Node:
    def __init__(self,key,val):
        self.next=None
        self.prev=None
        self.key=key
        self.val=val

class LRUCache:

    def __init__(self, capacity: int):
        self.map={}
        self.cap=capacity
        self.prev=Node(0,0)
        self.next=Node(0,0)
        self.prev.next=self.next
        self.next.prev=self.prev
        
    
    def insert(self,node):
        l=self.next.prev
        r=self.next
        l.next=node
        r.prev=node
        node.next=r
        node.prev=l



    def remove(self,node):
        l=node.prev
        r=node.next
        l.next=r
        r.prev=l
        node.next=node.prev=None




    def get(self, key: int) -> int:
        if key not in self.map:
            return -1
        self.remove(self.map[key])
        self.insert(self.map[key])
        return self.map[key].val

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            #remove that node
            self.remove(self.map[key])
        self.map[key]=Node(key,value)
        self.insert(self.map[key])
        if self.cap<len(self.map):
            lru=self.prev.next
            self.remove(lru)
            del self.map[lru.key]
        

class Node:
    def __init__(self, key,val):
        self.key=key
        self.val=val
        self.next=None
        self.prev=None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap=capacity
        self.left=Node(0,0)
        self.right=Node(0,0)
        self.left.next=self.right
        self.right.prev=self.left
        self.map={}
    
    def remove(self,node):

        prev=node.prev
        nxt=node.next
        prev.next=nxt
        nxt.prev=prev

    def  insert(self,node):
        node.next=self.right
        node.prev=self.right.prev
        prev=self.right.prev
        prev.next=node
        self.right.prev=node

        

    def get(self, key: int) -> int:
        if key in self.map:
            node=self.map[key]
            
            self.remove(node)
            self.insert(node)
            return node.val
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node=self.map[key]
            node.val=value
            self.remove(node)
            self.insert(node)

        else:
            node=Node(key,value)
            self.map[key]=node
            self.insert(node)
            if len(self.map)>self.cap:
                lru=self.left.next
                
                self.remove(lru)
                del self.map[lru.key]
        print(node.key,node.val)
        

        

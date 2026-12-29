# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        def getKth(node,k):
            while node and k>0:
                k-=1
                node=node.next
            return node
        

        dummy=ListNode(0)
        dummy.next=head
        groupPrev=dummy
        while True:
            cur=groupPrev.next
            kth=getKth(groupPrev,k)
            if not kth:
                return dummy.next
            groupPrev.next=kth
            prev=kth.next
            groupNext=kth.next
            tail=cur

            while cur and cur!= groupNext:
                tmp=cur.next
                cur.next=prev
                prev=cur
                cur=tmp
            
            groupPrev=tail

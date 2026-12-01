# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy=ListNode(0)
        dummy.next=head
        prev=dummy
        cur=head
        for i in range(n):
            cur=cur.next
        if cur:
            prev=prev.next
        while cur and cur.next:
            cur=cur.next
            prev=prev.next
        prev.next=prev.next.next
        return dummy.next      
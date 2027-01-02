# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        q = dummy
        p = head

        while n > 0:
            p = p.next
            n -= 1

        while p:
            q = q.next
            p = p.next

        q.next = q.next.next
        return dummy.next
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class NodeWrapper:
    def __init__(self, node):
        self.node = node

    def __lt__(self, other):
        return self.node.val < other.node.val

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        
        heap = []
        heads = len(lists)
        for i in range(heads):
            if lists[i]:
                heapq.heappush(heap, NodeWrapper(lists[i]))
        result_linked_list = ListNode()
        p = result_linked_list
        while heap:
            p.next = heapq.heappop(heap).node
            if p.next.next:
                heapq.heappush(heap, NodeWrapper(p.next.next))
            p = p.next
        return result_linked_list.next
        
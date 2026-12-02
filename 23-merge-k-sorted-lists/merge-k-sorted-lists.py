# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        heap = []

        # Insert first node of each list
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))

        dummy = ListNode(0)
        current = dummy

        while heap:

            val, i, node = heapq.heappop(heap)

            # Add smallest node to result
            current.next = node
            current = current.next

            # Insert next node from the same list
            if node.next:
                heapq.heappush(
                    heap, (node.next.val, i, node.next)
                )

        return dummy.next
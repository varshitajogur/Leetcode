
import heapq

class Solution:
    def mergeKLists(self, lists):

        heap = []

        # Insert first node of every linked list
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))

        dummy = ListNode(0)
        curr = dummy

        while heap:

            # Get smallest node
            val, i, node = heapq.heappop(heap)

            # Attach it to result
            curr.next = node
            curr = curr.next

            # Insert next node from same list
            if node.next:
                heapq.heappush(
                    heap,
                    (node.next.val, i, node.next)
                )

        curr.next = None

        return dummy.next

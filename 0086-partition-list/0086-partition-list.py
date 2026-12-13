
class Solution:
    def partition(self, head, x):

        # Create two dummy nodes
        small = ListNode(0)
        large = ListNode(0)

        # Create pointers
        small_tail = small
        large_tail = large

        # Traverse the original list
        while head:

            if head.val < x:
                small_tail.next = head
                small_tail = small_tail.next

            else:
                large_tail.next = head
                large_tail = large_tail.next

            head = head.next

        # Connect both partitions
        large_tail.next = None
        small_tail.next = large.next

        return small.next

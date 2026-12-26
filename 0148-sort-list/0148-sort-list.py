
class Solution:
    def sortList(self, head):

        if not head or not head.next:
            return head

        # Find the length of linked list
        length = 0
        curr = head

        while curr:
            length += 1
            curr = curr.next

        dummy = ListNode(0)
        dummy.next = head

        size = 1

        while size < length:
            curr = dummy.next
            tail = dummy

            while curr:

                # Split first list
                left = curr
                right = self.split(left, size)

                # Split second list
                curr = self.split(right, size)

                # Merge both lists
                merged = self.merge(left, right)

                tail.next = merged[0]
                tail = merged[1]

            size *= 2

        return dummy.next

    def split(self, head, size):

        if not head:
            return None

        for i in range(size - 1):
            if head.next:
                head = head.next
            else:
                break

        second = head.next
        head.next = None

        return second

    def merge(self, left, right):

        dummy = ListNode(0)
        tail = dummy

        while left and right:

            if left.val <= right.val:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next

            tail = tail.next

        tail.next = left if left else right

        while tail.next:
            tail = tail.next

        return dummy.next, tail

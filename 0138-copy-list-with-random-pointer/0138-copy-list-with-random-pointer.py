
class Solution:
    def copyRandomList(self, head):
        if head is None:
            return None

        old_to_new = {}

        # Step 1: Create copies of all nodes
        current = head

        while current:
            old_to_new[current] = Node(current.val)
            current = current.next

        # Step 2: Connect next and random pointers
        current = head

        while current:
            old_to_new[current].next = old_to_new.get(current.next)
            old_to_new[current].random = old_to_new.get(current.random)

            current = current.next

        # Step 3: Return copied linked list
        return old_to_new[head]

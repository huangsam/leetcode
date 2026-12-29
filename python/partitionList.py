# https://leetcode.com/problems/partition-list/

from python.model.linked_list import ListNode


class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        """
        Partition a linked list around a value x.

        Partition nodes < x and >= x, preserving the order of the nodes.

        One approach to achieving the constraints above is to:

        - Build partial 1 with things < x
        - Build partial 2 with things >= x
        - Each time a new node is built, unlink old next pointer
        - Track the head and tail of both partial lists
        - Link tail of partial 1 with head of partial 2
        - Return head of the partial 1

        Complexity:
        - Time: O(n)
        - Space: O(1)
        """
        if not head:
            return None

        lt_head = ListNode()
        ge_head = ListNode()

        curr = head
        lt_tail = lt_head
        ge_tail = ge_head

        while curr:
            temp = curr.next

            if curr.val < x:
                lt_tail.next = curr
                lt_tail = curr
            else:
                ge_tail.next = curr
                ge_tail = curr

            curr.next = None
            curr = temp

        if lt_head is not lt_tail:
            lt_tail.next = ge_head.next
        else:
            lt_head.next = ge_head.next

        return lt_head.next

# https://leetcode.com/problems/insertion-sort-list/

from python.model.linked_list import ListNode


class Solution:
    def insertionSortList(self, head: ListNode) -> ListNode:
        """
        Sort a linked list using insertion sort.

        We maintain a sorted portion of the list starting from a dummy node. For each
        unsorted node, we find its correct position in the sorted part and insert it
        there, effectively building the sorted list incrementally.

        Complexity:
        - Time: O(n^2)
        - Space: O(1)
        """
        p = dummy = ListNode(0)
        cur = dummy.next = head
        while cur and cur.next:
            val = cur.next.val
            if cur.val < val:
                cur = cur.next
                continue
            if p.next.val > val:
                p = dummy
            while p.next.val < val:
                p = p.next
            new = cur.next
            cur.next = new.next
            new.next = p.next
            p.next = new
        return dummy.next

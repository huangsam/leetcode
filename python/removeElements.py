# https://leetcode.com/problems/remove-linked-list-elements/

from python.model.linked_list import ListNode


class Solution:
    def removeElements(self, head: ListNode, val: int) -> ListNode:
        """
        Remove all nodes with a specific value from a linked list.

        Use a dummy node to simplify head removal. Iterate with prev and cur pointers.

        If cur.val == val, skip it by setting prev.next = cur.next. Else, move prev to cur.

        Return dummy.next.

        Complexity:
        - Time: O(n)
        - Space: O(1)
        """
        root_node = prev_node = ListNode(-1)
        prev_node.next = head
        cur_node = head
        while cur_node is not None:
            if cur_node.val == val:
                prev_node.next = cur_node.next
            else:
                prev_node = cur_node
            cur_node = cur_node.next
        return root_node.next

# https://leetcode.com/problems/copy-list-with-random-pointer/

from python.model.random_linked_list import Node


class Solution:
    def copyRandomList(self, head: Node | None) -> Node | None:
        """
        Create a deep copy of a linked list with random pointers.

        First pass: create copy nodes and interleave with originals (original ->
        copy -> original -> copy).

        Second pass: set random pointers for copies.

        Third pass: separate the two lists.

        Complexity:
        - Time: O(n)
        - Space: O(n)
        """
        if not head:
            return None

        old_to_new = {}

        curr = head
        while curr:
            old_to_new[curr] = Node(curr.val)
            curr = curr.next

        curr = head
        while curr:
            new_node = old_to_new[curr]
            new_node.next = old_to_new.get(curr.next)
            new_node.random = old_to_new.get(curr.random)
            curr = curr.next

        return old_to_new[head]

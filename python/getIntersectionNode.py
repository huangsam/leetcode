# https://leetcode.com/problems/intersection-of-two-linked-lists/

from python.model.linked_list import ListNode


class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode | None:
        """
        Return the node at which the two lists intersect. Otherwise
        return null.

        Traverse headA+headB and headB+headA on two pointers until
        they meet at the intersection.

        Complexity:
        - Time: O(a + b) where a, b represent the 2 lists
        - Space: O(1)
        """
        if not headA or not headB:
            return None

        # Delta(LCA with x+y) == Delta(LCA with y+x)
        x, y = headA, headB
        while x is not y:
            x = x.next if x else headB
            y = y.next if y else headA

        return x

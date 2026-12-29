# https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array/

from python.model.linked_list import ListNode


class Solution:
    def modifiedList(self, nums: list[int], head: ListNode | None) -> ListNode | None:
        """
        Remove nodes from linked list that are present in array.

        We convert nums to a set for O(1) lookups. Then traverse the linked list,
        removing nodes whose values are in the set by adjusting pointers.

        Complexity:
        - Time: O(n + m)
        - Space: O(n)
        """
        num_set = set(nums)
        first = current = head
        prev = None

        while current is not None:
            tmp = current.next

            if current.val in num_set:
                if first is current:
                    first = tmp
                elif prev is not None:
                    prev.next = tmp

                # Current is cleared away and prev remains. So prev
                # pointer does not need to change at all
            else:
                prev = current

            current = tmp

        return first

# https://leetcode.com/problems/flatten-binary-tree-to-linked-list/

from python.model.binary_tree import TreeNode


class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Flatten a binary tree to a linked list in-place.

        Recursively flatten left and right subtrees. Then, set root.right to the
        flattened left subtree.

        Find the end of the flattened left, set its right to the flattened right.
        Set root.left to None.

        Complexity:
        - Time: O(n)
        - Space: O(h)
        """
        if root is None:
            return

        if root.left is None:
            self.flatten(root.right)
            return

        self.flatten(root.left)
        self.flatten(root.right)

        left, right = root.left, root.right

        root.left = None
        root.right = left

        curr = root.right
        while curr.right is not None:
            curr = curr.right

        curr.right = right

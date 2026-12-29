# https://leetcode.com/problems/symmetric-tree/

from python.model.binary_tree import TreeNode


class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        """
        Determine if a binary tree is symmetric around its center.

        Use a recursive helper function to check if two subtrees are mirrors:
        they must have the same structure and node values, with the left subtree
        of one matching the right subtree of the other, and vice versa.

        Complexity:
        - Time: O(n)
        - Space: O(h)
        """
        if not root:
            raise ValueError("The input tree must have at least one node")
        return self._mirrorWorker(root.left, root.right)

    def _mirrorWorker(self, left: TreeNode | None, right: TreeNode | None) -> bool:
        if left is None and right is None:
            return True
        elif not (left is not None and right is not None):
            return False

        if not self._mirrorWorker(left.left, right.right):
            return False
        elif not self._mirrorWorker(left.right, right.left):
            return False

        if left.val != right.val:
            return False

        return True

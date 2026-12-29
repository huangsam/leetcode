# https://leetcode.com/problems/balanced-binary-tree/

from python.model.binary_tree import TreeNode


class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        """
        Determine if a binary tree is height-balanced.

        Use a helper to calculate the height of the tree. If the helper
        returns -1, then the tree is not balanced. Otherwise, it is.

        Complexity:
        - Time: O(n)
        - Space: O(h)
        """
        return self._nodeHeight(root) != -1

    def _nodeHeight(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        left_height = self._nodeHeight(root.left)
        right_height = self._nodeHeight(root.right)

        if left_height == -1 or right_height == -1:
            return -1
        elif abs(left_height - right_height) > 1:
            return -1

        return max(left_height, right_height) + 1

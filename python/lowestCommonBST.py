# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/

from python.model.binary_tree import TreeNode


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        Given a BST, return the LCA of nodes p and q.

        We keep traversing until the current node is in between the
        lower and higher node values. We are sure of this because the
        problem states that tree numbers are unique.

        Complexity:
        - Time: O(h) where h is tree height
        - Space: O(1)
        """
        lo, hi = (p, q) if p.val < q.val else (q, p)
        cur = root
        while cur:
            if lo.val <= cur.val <= hi.val:
                return cur
            cur = cur.right if cur.val < lo.val else cur.left
        raise ValueError("p and q must exist in the BST")

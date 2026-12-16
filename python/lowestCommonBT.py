# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

from python.model.binary_tree import TreeNode


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        Find the lowest common ancestor for p and q given root. Assume
        that p and q exist in the tree.

        Uses post-order traversal to find p and q, then finds the
        common ancestor, then propagates it up to the root.

        Complexity:
        - Time: O(n)
        - Space: O(h) where h is tree height
        """

        def recurse(node: TreeNode | None) -> TreeNode | None:
            if node is None:
                return None
            if node is p or node is q:
                return node
            lhs = recurse(node.left)
            rhs = recurse(node.right)
            # Handles case where p and q are split
            if lhs and rhs:
                return node
            # Propagates answer from either subtree
            return lhs if lhs else rhs

        if answer := recurse(root):
            return answer
        raise ValueError("root must have p and q for this problem")

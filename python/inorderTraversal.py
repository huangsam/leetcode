# https://leetcode.com/problems/binary-tree-inorder-traversal/

from python.model.binary_tree import TreeNode


class Solution:
    def inorderTraversal(self, root: TreeNode) -> list[int]:
        """
        Perform inorder traversal of a binary tree.

        Recursively visit left subtree, then append root value, then visit right subtree.

        Complexity:
        - Time: O(n)
        - Space: O(h)
        """
        if root is None:
            return []

        result = self.inorderTraversal(root.left)
        result.append(root.val)
        result.extend(self.inorderTraversal(root.right))

        return result

    def inorderTraversalIterative(self, root: TreeNode) -> list[int]:
        """
        Perform inorder traversal of a binary tree using an iterative approach.

        Complexity:
        - Time: O(n)
        - Space: O(h)
        """
        visited: list[int] = []
        c = root
        s = []

        while c is not None or len(s) > 0:
            while c is not None:
                s.append(c)
                c = c.left

            c = s.pop()
            visited.append(c.val)

            c = c.right

        return visited

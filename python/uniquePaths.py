# https://leetcode.com/problems/unique-paths/


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        """
        Count the number of unique paths in a grid from top-left to bottom-right.

        Use dynamic programming with a 2D memo array where memo[r][c] is the number
        of ways to reach the end from (r,c).

        Fill the array from bottom-right to top-left: for each cell, add the ways from
        below and right, with base cases of 1 for the last row and column.

        Complexity:
        - Time: O(m * n)
        - Space: O(m * n)
        """
        dp = [[0] * n for _ in range(m)]

        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1, -1):
                if r == m - 1 and c == n - 1:
                    dp[r][c] = 1
                if r + 1 < m:
                    dp[r][c] += dp[r + 1][c]
                if c + 1 < n:
                    dp[r][c] += dp[r][c + 1]

        return dp[0][0]

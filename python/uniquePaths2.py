# https://leetcode.com/problems/unique-paths-ii/


class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        """
        Count unique paths in a grid with obstacles from top-left to bottom-right.

        Use DP: memo[r][c] is ways to end from (r,c).
        If obstacle (1), 0; else, sum from (r+1,c) and (r,c+1).

        Fill from bottom-right: last row and column have 1 if no obstacle and reachable.

        Complexity:
        - Time: O(m * n)
        - Space: O(m * n)
        """
        rows, cols = len(obstacleGrid), len(obstacleGrid[0])
        dp = [[0] * cols for _ in range(rows)]

        for r in range(rows - 1, -1, -1):
            for c in range(cols - 1, -1, -1):
                if obstacleGrid[r][c] == 0:
                    if r == rows - 1 and c == cols - 1:
                        dp[r][c] = 1
                    if r + 1 < rows:
                        dp[r][c] += dp[r + 1][c]
                    if c + 1 < cols:
                        dp[r][c] += dp[r][c + 1]

        return dp[0][0]

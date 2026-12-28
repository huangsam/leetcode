# https://leetcode.com/problems/shortest-path-in-binary-matrix/

from collections import deque


class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        """
        Given an nxn binary matrix grid, return the length of the shortest clear
        path. A clear path works if all visited cells are 0 and the cells are
        connected in 8 directions. The length is the number of visited cells.

        Classic BFS problem with 0s as the key constraint and using 0,0 as the
        starting point.

        Complexity:
        - Time: O(n^2) for nxn grid
        - Space: O(n^2)
        """
        n = len(grid)
        if grid[0][0] == 1 or grid[n - 1][n - 1] == 1:
            return -1

        directions = [
            # Row above
            (-1, -1),
            (-1, 0),
            (-1, 1),
            # Same row
            (0, -1),
            (0, 1),
            # Row below
            (1, -1),
            (1, 0),
            (1, 1),
        ]

        # Represents (row, col, dist)
        queue: deque[tuple[int, int, int]] = deque([(0, 0, 1)])
        # Represents enqueued nodes
        visited: set[tuple[int, int]] = {(0, 0)}

        while queue:
            r, c, dist = queue.popleft()
            if r == n - 1 and c == n - 1:
                return dist

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited and grid[nr][nc] == 0:
                    visited.add((nr, nc))
                    queue.append((nr, nc, dist + 1))

        return -1

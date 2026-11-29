# https://leetcode.com/problems/min-cost-to-connect-all-points/


import heapq


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        """
        Return the minimum cost to make all points connected.

        Classical application of Prim's algorithm. As with Dijkstra's, use a min
        heap but the cost is just distance for each edge, since we already have
        a global accumulator.

        Complexity:
        - Time: O(e log v) where e = n^2 and v = n
        - Space: O(v + e)
        """
        n = len(points)

        # Hold the total cost for each newly added point
        total_cost = 0
        # Prevent redundant work and wrong total at the end
        visited = set()
        # Represents (edge_cost, point_index)
        min_heap = [(0, 0)]

        while min_heap:
            # Choose the cheapest guy to minimize costs
            cost, i = heapq.heappop(min_heap)

            if i in visited:
                continue

            visited.add(i)
            total_cost += cost

            if len(visited) == n:
                return total_cost

            x1, y1 = points[i]
            for j in range(n):
                if j not in visited:
                    x2, y2 = points[j]
                    dist = abs(x1 - x2) + abs(y1 - y2)
                    heapq.heappush(min_heap, (dist, j))

        return total_cost

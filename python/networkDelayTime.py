# https://leetcode.com/problems/network-delay-time/

import heapq
from collections import defaultdict


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        """
        Return the minimum time it takes for all the n nodes to receive the signal.
        Note that times[i] = (ui, vi, wi) where ui, vi is the directed rel and wi
        is the cost.

        The key insight is using a min-heap for BFS instead of a deque since the
        cost of each hop is NOT just the value 1.

        Complexity:
        - Time: O(e log v) where e = edge count and v = node count
        - Space: O(e + v)
        """
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append((v, w))

        # Min-heap with (time_so_far, starting_node)
        min_heap = [(0, k)]
        # Visited set for everything
        visited = set()

        # Process nodes in order of smallest accumulated time
        while min_heap:
            time, node = heapq.heappop(min_heap)
            if node in visited:
                continue

            visited.add(node)
            if len(visited) == n:
                return time

            for nei, weight in adj.get(node, ()):
                if nei not in visited:
                    heapq.heappush(min_heap, (time + weight, nei))

        # If heap empties before reaching all n nodes
        return -1

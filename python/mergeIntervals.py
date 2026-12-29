# https://leetcode.com/problems/merge-intervals/


class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        """
        Merge overlapping intervals.

        Sort the intervals by their start times. Then iterate through the sorted list, for
        each interval, if it overlaps with the last in result (current start <= last end),
        merge by updating the end. Otherwise, append the interval to result.

        Complexity:
        - Time: O(n * log(n))
        - Space: O(n)
        """
        intervals.sort()

        # Assume that there is at least one interval
        result = [intervals[0]]

        for curr_interval in intervals[1:]:
            prev_interval = result[-1]
            new_interval = self._newInterval(prev_interval, curr_interval)

            if new_interval is not None:
                result[-1] = new_interval
            else:
                result.append(curr_interval)

        return result

    def _newInterval(self, first, second) -> list[int] | None:
        start_1, end_1 = first
        start_2, end_2 = second

        if start_2 <= end_1 <= end_2:
            return [start_1, end_2]
        elif end_1 > end_2:
            return [start_1, end_1]

        # We do not need to check the inverse since the original
        # interval list is fully sorted, so we know for sure that
        # start_1 <= start_2
        return None

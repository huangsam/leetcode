# https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        """
        Find the starting and ending position of a target value.

        Perform two closed searches, where the first finds the left boundary
        and the second finds the right boundary.

        Complexity:
        - Time: O(log(n))
        - Space: O(1)
        """
        if not nums:
            return [-1, -1]
        lhs = self._findBoundary(nums, target, True)
        rhs = self._findBoundary(nums, target, False)
        return [-1, -1] if lhs == -1 else [lhs, rhs]

    def _findBoundary(self, nums: list[int], target: int, find_left: bool) -> int:
        """Binary search to find leftmost or rightmost occurrence."""
        lo, hi = 0, len(nums) - 1
        result = -1

        while lo <= hi:
            mid = lo + (hi - lo) // 2
            if nums[mid] == target:
                result = mid
                if find_left:
                    hi = mid - 1  # Search left for first occurrence
                else:
                    lo = mid + 1  # Search right for last occurrence
            elif nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1

        return result

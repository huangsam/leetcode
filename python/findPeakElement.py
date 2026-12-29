# https://leetcode.com/problems/find-peak-element/


class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        """
        Find a peak element in an array where nums[i] > nums[i+1] and nums[i] > nums[i-1].
        Assume that a peak exists.

        Use binary search: compare nums[mid] and nums[mid+1] to determine how we
        should move towards the peak. This works given the current mid approach.
        If we compare nums[mid] and nums[mid-1], then lo/mid/hi would change.

        Complexity:
        - Time: O(log(n))
        - Space: O(1)
        """
        lo, hi = 0, len(nums) - 1

        while lo < hi:
            mid = lo + (hi - lo) // 2

            if nums[mid] < nums[mid + 1]:
                # If nums[mid] is less than the element to its right,
                # then a peak must exist to the right of mid
                lo = mid + 1
            else:
                # Otherwise (nums[mid] >= nums[mid+1]),
                # a peak could be mid itself, or to the left of mid
                hi = mid

        # lo == hi and this index points to a peak element
        return lo

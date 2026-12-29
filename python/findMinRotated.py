# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/


class Solution:
    def findMin(self, nums: list[int]) -> int:
        """
        Find the minimum element in a rotated sorted array.

        Use binary search: if nums[mid] > nums[hi], the min is in the right half, so lo = mid + 1.

        Otherwise, the min is in the left half, hi = mid.

        Complexity:
        - Time: O(log(n))
        - Space: O(1)
        """
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]

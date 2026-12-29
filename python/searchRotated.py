# https://leetcode.com/problems/search-in-rotated-sorted-array/


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        """
        Search for a target in a rotated sorted array.

        If left half is sorted, check if target is in left range.
        If right half is sorted, use a similar approach.

        Complexity:
        - Time: O(log(n))
        - Space: O(1)
        """
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            if target == nums[mid]:
                return mid

            # Case 1: The left half is sorted
            if nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1

            # Case 2: The right half is sorted
            else:
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return -1

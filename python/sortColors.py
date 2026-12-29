# https://leetcode.com/problems/sort-colors/


class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Sort an array with values 0, 1, and 2 in-place.

        Use Dutch flag algorithm with three pointers: lo (next 0 position), mid
        (current), hi (next 2 position).

        If nums[mid] == 0, swap with lo and increment lo and mid.
        If 2, swap with hi and decrement hi.
        If 1, increment mid.

        Complexity:
        - Time: O(n)
        - Space: O(1)
        """
        lo, mid, hi = 0, 0, len(nums) - 1
        while mid <= hi:
            if nums[mid] == 0:
                nums[lo], nums[mid] = nums[mid], nums[lo]
                lo += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            elif nums[mid] == 2:
                nums[mid], nums[hi] = nums[hi], nums[mid]
                hi -= 1

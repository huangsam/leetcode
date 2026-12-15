# https://leetcode.com/problems/rotate-array/


class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Rotate an array to the right by k steps.

        Approach:
        - Reverse all numbers to correct positions in reverse order
        - Reverse k numbers back to correct order
        - Reverse remainder back to correct order

        Complexity:
        - Time: O(n)
        - Space: O(1)
        """
        op_count = k % len(nums)
        n = len(nums) - 1
        self._reverse(nums, 0, n)
        self._reverse(nums, 0, op_count - 1)
        self._reverse(nums, op_count, n)

    def _reverse(self, nums: list[int], a: int, b: int) -> None:
        while a < b:
            nums[a], nums[b] = nums[b], nums[a]
            a, b = a + 1, b - 1

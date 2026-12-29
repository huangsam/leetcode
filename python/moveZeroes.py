# https://leetcode.com/problems/move-zeroes/


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Move all zeros to the end of an array with the typical swap approach.

        Use a two-pointer approach: iterate through the array, and when a
        non-zero element is found, swap it with the element at the current "non-zero"
        position, then increment that position. This effectively moves all
        zeros to the end in-place.

        Complexity:
        - Time: O(n)
        - Space: O(1)
        """
        non_zero_found = 0

        for i in range(0, len(nums)):
            if nums[i] != 0:
                nums[i], nums[non_zero_found] = nums[non_zero_found], nums[i]
                non_zero_found += 1

    def moveZeroesSingleWrite(self, nums: list[int]) -> None:
        """
        Move all zeros to the end of an array with a single write.

        Use a two-pointer approach: first, fill in all non-zero elements at the
        start of the array, then fill in zeros for the remaining positions.
        This minimizes the number of writes to the array.

        Complexity:
        - Time: O(n)
        - Space: O(1)
        """
        slow = 0

        for fast in range(len(nums)):
            if nums[fast] != 0:
                if slow != fast:
                    nums[slow] = nums[fast]
                slow += 1

        while slow < len(nums):
            if nums[slow] != 0:
                nums[slow] = 0
            slow += 1

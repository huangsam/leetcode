# https://leetcode.com/problems/search-insert-position/


class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        """
        Find the index where a target would be inserted in a sorted array.

        Use boundary-style while loop to check. Include len(nums) in
        the search space, since it's a valid answer in this case.

        Complexity:
        - Time: O(log(n))
        - Space: O(1)
        """
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = lo + (hi - lo) // 2

            # Case 1: mid cannot be the one that we insert into
            if nums[mid] < target:
                lo = mid + 1

            # Case 2: mid >= target, so mid could be the insertion point
            else:
                hi = mid

        # Handles the case where insert happens after len(nums)-1
        return lo

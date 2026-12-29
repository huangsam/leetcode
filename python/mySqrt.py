# https://leetcode.com/problems/sqrtx/


class Solution:
    def mySqrt(self, x: int) -> int:
        """
        Calculate the square root of x rounded down to nearest integer.

        Use target-style while loop to check. Include x in the target, since
        that covers edge cases x=0 and x=1.

        Complexity:
        - Time: O(log(x))
        - Space: O(1)
        """
        lo, hi = 0, x
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            mid_sq = mid * mid

            if mid_sq == x:
                return mid

            if mid_sq < x:
                lo = mid + 1
            else:
                hi = mid - 1

        # Return the floor root, since lo*lo > x at this point
        return hi

# https://leetcode.com/problems/happy-number/


class Solution:
    def isHappy(self, n: int) -> bool:
        """
        Determine if a number is a happy number.

        Use a set to track numbers we've seen to detect cycles. Repeatedly
        calculate the sum of the squares of the digits of the current number
        until we reach 1 (happy) or detect a cycle (not happy).

        Complexity:
        - Time: O(log(n))
        - Space: O(log(n))
        """
        seen_nums: set[int] = set()
        current = n

        while current != 1:
            current = self._getSquareDigits(current)

            if current in seen_nums:
                return False

            seen_nums.add(current)

        return True

    def _getSquareDigits(self, val: int) -> int:
        result = 0

        # We are gauranteed that val >= 1
        while val > 0:
            result += (val % 10) ** 2
            val //= 10

        return result

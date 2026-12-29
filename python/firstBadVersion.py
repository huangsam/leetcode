# https://leetcode.com/problems/first-bad-version/

# Example of a possible answer (>=1)
ANSWER = 4


def isBadVersion(version: int) -> bool:
    """Assume that this function is provided."""
    return version >= ANSWER


class Solution:
    def firstBadVersion(self, n: int) -> int:
        """
        Find the first bad version using binary search.

        Complexity:
        - Time: O(log(n))
        - Space: O(1)
        """
        lo, hi = 1, n
        while lo < hi:
            mid = lo + (hi - lo) // 2

            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid + 1

        return lo

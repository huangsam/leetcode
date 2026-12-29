# https://leetcode.com/problems/removing-stars-from-a-string/


class Solution:
    def removeStars(self, s: str) -> str:
        """
        Return the string after removing stars and the closest non-star characters
        to their left.

        Complexity:
        - Time: O(n)
        - Space: O(n)
        """
        builder: list[str] = []
        for ch in s:
            if ch == "*":
                builder.pop()
            else:
                builder.append(ch)
        return "".join(builder)

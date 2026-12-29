# https://leetcode.com/problems/is-subsequence/


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        """
        Determine if s is a subsequence of t.

        Look for characters of s in t in an orderly fashion. Ignore
        characters that do not match. Keep a counter of characters in
        s that match. If we have the counter match the length of s, then
        we return true. Otherwise, we return false.

        Complexity:
        - Time: O(n)
        - Space: O(1)
        """
        char_count = 0

        for ch in t:
            if s and s[char_count] == ch:
                char_count += 1

            if char_count == len(s):
                return True

        # Handles special case of s and t being empty
        return char_count == len(s)

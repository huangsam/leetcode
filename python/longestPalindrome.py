# https://leetcode.com/problems/longest-palindromic-substring/


class Solution:
    def longestPalindrome(self, s: str) -> str:
        """
        Find the longest palindromic substring.

        We use the expand around center approach. For each character in the string,
        we consider it as the center of a potential palindrome and expand outwards
        to find the longest odd-length palindrome. We also check between characters
        for even-length palindromes. By comparing the lengths of these palindromes
        at each center, we track the overall longest one found.

        Complexity:
        - Time: O(n^2)
        - Space: O(1)
        """
        if not s:
            return ""

        longest_start = 0
        longest_length = 0

        for i in range(len(s)):
            # The returned indices will be (start, end_inclusive)
            start1, end1 = self._expandAroundCenter(s, i, i)
            len1 = end1 - start1 + 1

            start2, end2 = self._expandAroundCenter(s, i, i + 1)
            len2 = end2 - start2 + 1

            if len1 > len2:
                current_start = start1
                current_length = len1
            else:
                current_start = start2
                current_length = len2

            if current_length > longest_length:
                longest_length = current_length
                longest_start = current_start

        return s[longest_start : longest_start + longest_length]

    def _expandAroundCenter(self, s: str, left: int, right: int) -> tuple[int, int]:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1

        # At this point, `left` is one position to the left of the actual palindrome start,
        # and `right` is one position to the right of the actual palindrome end.
        # So, the actual start index is `left + 1`
        # and the actual end index (inclusive) is `right - 1`.
        return (left + 1, right - 1)

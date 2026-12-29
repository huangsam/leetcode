# https://leetcode.com/problems/reverse-vowels-of-a-string/


class Solution:
    def reverseVowels(self, s: str) -> str:
        """
        Reverse only the vowels in a string.

        This illustrates the two-pointer technique.
        It only uses O(n) space without auxilliary structures.
        If we did it with a one-pass approach, we would have needed extra
        space to store the vowels and their indices for swapping later on.

        Complexity:
        - Time: O(n)
        - Space: O(n)
        """
        chars = list(s)
        vowels = set("aeiouAEIOU")

        left, right = 0, len(chars) - 1

        while left < right:
            while left < right and chars[left] not in vowels:
                left += 1
            while left < right and chars[right] not in vowels:
                right -= 1

            chars[left], chars[right] = chars[right], chars[left]
            left += 1
            right -= 1

        return "".join(chars)

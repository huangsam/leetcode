# https://leetcode.com/problems/roman-to-integer/


class Solution:
    def romanToInt(self, s: str) -> int:
        """
        Convert a Roman numeral to an integer.

        Approach this problem with a single pass, subtracting a value
        when it is smaller than the next value.

        Time: O(n)
        Space: O(1)
        """
        mapping = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        total = 0

        for i, ch in enumerate(s):
            value = mapping[ch]
            if i + 1 < len(s) and value < mapping[s[i + 1]]:
                total -= value
            else:
                total += value

        return total

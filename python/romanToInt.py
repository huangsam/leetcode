# https://leetcode.com/problems/roman-to-integer/


class Solution:
    def romanToInt(self, s: str) -> int:
        """
        Convert a Roman numeral to an integer.

        Scan left to right, treating a value less than the next value as
        subtractive. Accumulate repeated or descending values into the total.

        Time: O(n)
        Space: O(1)
        """
        mapping = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

        curr_seq: list[str] = []
        total = 0

        for ch in s:
            if curr_seq:
                prev_val = mapping[curr_seq[-1]]
                curr_val = mapping[ch]

                # Subtract the preceding value for pairs like IV and IX
                if prev_val < curr_val:
                    total += curr_val - prev_val
                    curr_seq = []
                    continue

                # Flush a repeated or descending run
                elif prev_val > curr_val:
                    total += prev_val * len(curr_seq)
                    curr_seq = []

            curr_seq.append(ch)

        if len(curr_seq) > 0:
            return total + (mapping[curr_seq[-1]] * len(curr_seq))

        return total

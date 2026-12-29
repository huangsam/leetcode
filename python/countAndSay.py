# https://leetcode.com/problems/count-and-say/


class Solution:
    def countAndSay(self, n: int) -> str:
        """
        Generate the nth term of the count-and-say sequence.

        Start with '1'. For each subsequent term, iterate through the current
        string, counting consecutive identical digits.

        For each group, append the count followed by the digit to build the next term.

        Complexity:
        - Time: O(n * m)
        - Space: O(m)
        """
        if n == 1:
            return "1"

        current_seq_str = "1"

        for _ in range(2, n + 1):
            next_seq_list: list[str] = []

            count = 1
            for j in range(len(current_seq_str)):
                if j + 1 < len(current_seq_str) and current_seq_str[j] == current_seq_str[j + 1]:
                    count += 1
                else:
                    next_seq_list.append(str(count))
                    next_seq_list.append(current_seq_str[j])
                    count = 1

            current_seq_str = "".join(next_seq_list)

        return current_seq_str

# https://leetcode.com/problems/fizz-buzz/


class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        """
        Return a string array where multiples of 3 are "Fizz", 5 are "Buzz", and
        both are "FizzBuzz".

        Iterate from 1 to n, checking each number's divisibility by 3 and 5 in order, and append
        the corresponding string to the result list.

        Complexity:
        - Time: O(n)
        - Space: O(n)
        """
        result = []
        for i in range(1, n + 1):
            if i % 3 == 0 and i % 5 == 0:
                result.append("FizzBuzz")
            elif i % 3 == 0:
                result.append("Fizz")
            elif i % 5 == 0:
                result.append("Buzz")
            else:
                result.append(str(i))
        return result

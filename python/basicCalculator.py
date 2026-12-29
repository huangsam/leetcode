# https://leetcode.com/problems/basic-calculator-ii/


class Solution:
    def calculate(self, s: str) -> int:
        """
        Implement a basic calculator to evaluate a simple expression string.

        Use a stack to handle operations. Iterate through the string, building numbers.

        When an operator is encountered, apply the previous operator to the current
        number and push to stack.

        Finally, sum the stack.

        Complexity:
        - Time: O(n)
        - Space: O(n)
        """
        if not s:
            return 0

        stack: list[int] = []
        num = 0
        op = "+"

        for i, ch in enumerate(s):
            if ch.isdigit():
                num = num * 10 + int(ch)

            if ch in ("+", "-", "/", "*") or i == len(s) - 1:
                match op:
                    case "+":
                        stack.append(num)
                    case "-":
                        stack.append(-num)
                    case "*":
                        tmp = stack.pop()
                        stack.append(tmp * num)
                    case "/":
                        tmp = stack.pop()
                        if tmp // num < 0 and tmp % num != 0:
                            stack.append(tmp // num + 1)
                        else:
                            stack.append(tmp // num)

                num = 0
                op = ch

        return sum(stack)

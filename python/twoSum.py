# https://leetcode.com/problems/two-sum/


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """
        Find two numbers that add up to a target value.

        Use a hashmap to store the numbers we have seen so far along with their indices.
        For each number in the array, calculate its complement and act upon whether it
        exists in the hashmap. This approach ensures we find the pair in a single pass.

        Complexity:
        - Time: O(n)
        - Space: O(n)
        """
        # Keep track of the numbers we have seen so far and their indices
        seen_numbers: dict[int, int] = {}

        for idx, num in enumerate(nums):
            complement = target - num

            if complement in seen_numbers:
                return [seen_numbers[complement], idx]

            seen_numbers[num] = idx

        raise RuntimeError("There should be exactly one solution")

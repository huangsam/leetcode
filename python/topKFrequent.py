# https://leetcode.com/problems/top-k-frequent-elements/

from collections import Counter, defaultdict


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        """
        Return the top K elements from nums as a list in any order.

        Takes advantage of the fact that frequency values are between
        1..len(nums) and that they are likely sparse in between.

        Complexity:
        - Time: O(n)
        - Space: O(n)
        """
        freq_map = Counter(nums)
        max_freq = -1

        bucket = defaultdict(list)
        for val, freq in freq_map.items():
            max_freq = max(max_freq, freq)
            bucket[freq].append(val)

        result = []
        for i in range(max_freq, 0, -1):
            for val in bucket.get(i, ()):
                result.append(val)
                if len(result) == k:
                    return result

        # Simply exists for production safety
        return result

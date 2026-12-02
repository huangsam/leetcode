# https://leetcode.com/problems/insert-delete-getrandom-o1/

import random


class RandomizedSet:
    """
    Randomized set supporting insert, remove, getRandom in O(1) average time.

    Approach:
    - Use list for values, dict for positions
    - When removing, swap old value with last value and update indices
    - Consider repeated inserts, deletes and 0/1 edge cases

    Complexity:
    - Time: O(1) worst for getRandom, O(1) average for the rest
    - Space: O(n) where n = nums count
    """

    def __init__(self):
        self.nums = []
        self.val_to_idx = {}

    def insert(self, val: int) -> bool:
        if val in self.val_to_idx:
            return False
        self.nums.append(val)
        self.val_to_idx[val] = len(self.nums) - 1
        return True

    def remove(self, val: int) -> bool:
        if val not in self.val_to_idx:
            return False
        # Get list indices
        orig_idx = self.val_to_idx[val]
        last_idx = self.val_to_idx[self.nums[-1]]
        # Get list values
        orig_val = self.nums[orig_idx]
        last_val = self.nums[last_idx]
        if orig_idx == last_idx:
            self.nums.pop()
            del self.val_to_idx[orig_val]
            return True
        # Delete and update values
        self.nums[orig_idx], self.nums[last_idx] = last_val, orig_val
        self.nums.pop()
        # Delete and update mapping
        del self.val_to_idx[orig_val]
        self.val_to_idx[last_val] = orig_idx
        return True

    def getRandom(self) -> int:
        return self.nums[random.randint(0, len(self.nums) - 1)]

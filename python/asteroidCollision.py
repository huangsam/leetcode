# https://leetcode.com/problems/asteroid-collision/


class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        """
        Find out the state of the asteroids after all collisions.

        The indices of the asteroids in the input list represent their positions.
        The absolute value of each element represents the size of the asteroid.
        The sign represents its direction (+ => right, - => left).
        Each asteroid moves at the same speed.

        Complexity:
        - Time: O(n)
        - Space: O(n)
        """
        st: list[int] = []
        for num in asteroids:
            # Right-moving asteroids never cause a collision
            if num > 0:
                st.append(num)
                continue

            while st and 0 < st[-1] < -num:
                st.pop()

            if not st or st[-1] < 0:
                st.append(num)
            elif st[-1] == -num:
                st.pop()

        return st

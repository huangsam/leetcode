# https://leetcode.com/problems/all-oone-data-structure/


class BucketNode:
    def __init__(self, freq: int) -> None:
        self.next = None
        self.prev = None
        self.set = set()
        self.freq = freq


class AllOne:
    """
    Design a data structure to store the strings' count with the ability
    to return the strings with minimum and maximum counts.

    Approach:
    - Use doubly-linked list of buckets for storing keys by freq
    - Pair this with a mapping of keys to buckets for fast access
    - Use inc, dec to maintain the bucket list and mapping
    - Return min and max using the head and tail respectively

    Complexity:
    - Time: O(1) for all operations
    - Space: O(n) for n items
    """

    def __init__(self) -> None:
        self.head = BucketNode(0)
        self.tail = BucketNode(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.mapping = {}

    def _insert_after(self, node: BucketNode, bucket: BucketNode) -> None:
        """Insert a bucket directly after a node in the linked list."""
        following = node.next
        node.next = bucket
        bucket.prev = node
        bucket.next = following
        following.prev = bucket

    def _remove_if_empty(self, bucket: BucketNode) -> None:
        """Unlink a bucket when it contains no keys."""
        if bucket.set:
            return
        bucket.prev.next = bucket.next
        bucket.next.prev = bucket.prev

    def inc(self, key: str) -> None:
        if key not in self.mapping:
            if (peek := self.head.next).freq == 1:
                peek.set.add(key)
                self.mapping[key] = peek
                return

            fresh = BucketNode(1)
            fresh.set.add(key)
            self._insert_after(self.head, fresh)
            self.mapping[key] = fresh
            return

        exist = self.mapping[key]
        if exist.freq + 1 == exist.next.freq:
            exist.next.set.add(key)
            self.mapping[key] = exist.next
        else:
            mid = BucketNode(exist.freq + 1)
            mid.set.add(key)
            self._insert_after(exist, mid)
            self.mapping[key] = mid

        exist.set.remove(key)
        self._remove_if_empty(exist)

    def dec(self, key: str) -> None:
        if key not in self.mapping:
            return

        exist = self.mapping[key]
        if exist.freq == 1:
            del self.mapping[key]
        elif exist.freq - 1 == exist.prev.freq:
            exist.prev.set.add(key)
            self.mapping[key] = exist.prev
        else:
            mid = BucketNode(exist.freq - 1)
            mid.set.add(key)
            self._insert_after(exist.prev, mid)
            self.mapping[key] = mid

        exist.set.remove(key)
        self._remove_if_empty(exist)

    def getMaxKey(self) -> str:
        if self.tail.prev is self.head:
            return ""
        return next(iter(self.tail.prev.set))

    def getMinKey(self) -> str:
        if self.head.next is self.tail:
            return ""
        return next(iter(self.head.next.set))


# Your AllOne object will be instantiated and called as such:
# obj = AllOne()
# obj.inc(key)
# obj.dec(key)
# param_3 = obj.getMaxKey()
# param_4 = obj.getMinKey()

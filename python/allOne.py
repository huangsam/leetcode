# https://leetcode.com/problems/all-oone-data-structure/


class BucketNode:
    def __init__(self, freq: int):
        self.next = None
        self.prev = None
        self.set = set()
        self.freq = freq


class AllOne:
    """
    Design a data structure to store the strings' count with the ability
    to return the strings with minimum and maximum counts.

    Use a doubly-linked list of bucket nodes, paired alongside a dict
    mapping of key to BucketNode.

    Complexity:
    - Time: O(1) for all operations
    - Space: O(n) for n items
    """

    def __init__(self):
        self.head = BucketNode(0)
        self.tail = BucketNode(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.mapping = {}

    def inc(self, key: str) -> None:
        if key not in self.mapping:
            if (peek := self.head.next).freq == 1:
                peek.set.add(key)
                self.mapping[key] = peek
                return

            fresh = BucketNode(1)
            fresh.set.add(key)
            fresh.prev = self.head

            prior = self.head.next
            self.head.next = fresh
            fresh.next = prior
            prior.prev = fresh

            self.mapping[key] = fresh
            return

        exist = self.mapping[key]
        if exist.freq + 1 == exist.next.freq:
            exist.next.set.add(key)
            self.mapping[key] = exist.next
        else:
            nxt = exist.next
            mid = BucketNode(exist.freq + 1)
            mid.set.add(key)
            exist.next = mid
            mid.prev = exist
            mid.next = nxt
            nxt.prev = mid
            self.mapping[key] = mid

        exist.set.remove(key)
        if not exist.set:
            exist.prev.next = exist.next
            exist.next.prev = exist.prev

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
            prv = exist.prev
            mid = BucketNode(exist.freq - 1)
            mid.set.add(key)
            exist.prev = mid
            mid.next = exist
            mid.prev = prv
            prv.next = mid
            self.mapping[key] = mid

        exist.set.remove(key)
        if not exist.set:
            exist.prev.next = exist.next
            exist.next.prev = exist.prev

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

class Node:
    def __init__ (self, key,val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity 
        self.key_value = dict()
        self.head = Node(0,0)
        self.tail  =Node(0,0)
        self.head.next = self.tail
        self.tail.prev = self.head


    def get(self, key: int) -> int:
        res = self.key_value.get(key,-1)
        if res == -1:
            return res
        res.prev.next = res.next
        res.next.prev = res.prev
        res.next = self.head.next
        res.next.prev =res
        res.prev = self.head
        self.head.next = res


        return res.val


    def put(self, key: int, value: int) -> None:
        if key in self.key_value:
            old = self.key_value[key]
            old.next.prev= old.prev
            old.prev.next =old.next

        self.key_value[key] = Node(key,value)
        new = self.key_value[key]
        new.next = self.head.next
        new.prev = self.head
        self.head.next = new
        new.next.prev= new
        self.head.next = self.key_value[key]
        if len(self.key_value)> self.capacity:
            lru = self.tail.prev
            self.key_value.pop(lru.key)
            lru.prev.next = lru.next

            lru.next.prev = lru.prev


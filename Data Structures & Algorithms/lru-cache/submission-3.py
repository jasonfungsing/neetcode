class Node:
    def __init__(self, key:int, value:int, prev:Node | None = None, next:Node | None = None):
        self.key = key
        self.value = value
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.size = capacity
        self.s = {} # key, Node
        self.start = Node(0,0,None,None)
        self.end = Node(0,0,self.start,None)
        self.start.next = self.end

    def get(self, key: int) -> int:
        if key in self.s.keys():
            node = self.s[key]
            prev = node.prev
            next = node.next
            prev.next = next
            next.prev = prev

            beforeEnd = self.end.prev
            beforeEnd.next = node
            node.prev = beforeEnd
            node.next = self.end
            self.end.prev = node
            return node.value
        else:
            return -1        

    def put(self, key: int, value: int) -> None:
        if key in self.s.keys():
            node = self.s[key]
            self.s[key].value = value
            prev = self.s[key].prev
            next = self.s[key].next
            prev.next = next
            next.prev = prev

            beforeEnd = self.end.prev
            beforeEnd.next = node
            node.prev = beforeEnd
            self.end.prev = node
            node.next = self.end
        else:
            prev = self.end.prev
            newNode = Node(key, value, prev, self.end) 
            prev.next = newNode
            self.s[key] = newNode
            self.end.prev = newNode

        if len(self.s) > self.size:
            leastNode = self.start.next
            afterNode = leastNode.next
            self.start.next = afterNode
            afterNode.prev = self.start
            del self.s[leastNode.key]








        

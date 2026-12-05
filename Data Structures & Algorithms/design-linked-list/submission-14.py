class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class MyLinkedList:

    def __init__(self):
        self.head = ListNode(-1)
        self.tail = ListNode(-1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, index: int) -> int:
        curr = self.head.next
        for i in range(index):
            if curr == self.tail:
                return -1
            curr = curr.next
        return curr.val


    def addAtHead(self, val: int) -> None:
        new_node = ListNode(val)
        self.head.next.prev = new_node
        new_node.next = self.head.next
        self.head.next = new_node
        new_node.prev = self.head

    def addAtTail(self, val: int) -> None:
        new_node = ListNode(val)
        new_node.prev = self.tail.prev
        self.tail.prev.next = new_node
        self.tail.prev = new_node
        new_node.next = self.tail

    def addAtIndex(self, index: int, val: int) -> None:
        new_node = ListNode(val)
        curr = self.head.next
        for i in range(index):
            if curr == self.tail:
                return
            curr = curr.next
        new_node.prev = curr.prev
        curr.prev.next = new_node
        curr.prev = new_node
        new_node.next = curr

    def deleteAtIndex(self, index: int) -> None:
        if index < 0:
            return
        curr = self.head.next
        for i in range(index):
            if curr == self.tail:
                return
            curr = curr.next
        if curr == self.tail:
            return
        prev_node = curr.prev
        next_node = curr.next
        prev_node.next = next_node
        next_node.prev = prev_node


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
from collections import deque

class MyStack:

    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()
        self.size = 0

    def push(self, x: int) -> None:
        self.q1.append(x)
        self.size += 1

    def pop(self) -> int:
        if self.size == 0:
            return None
        for _ in range(self.size - 1):
            self.q2.append(self.q1.popleft())
        popped = self.q1.popleft()
        self.size -= 1
        for _ in range(self.size):
            self.q1.append(self.q2.popleft())
        return popped

    def top(self) -> int:
        if self.size == 0:
            return None
        for _ in range(self.size - 1):
            self.q2.append(self.q1.popleft())
        the_top = self.q1.popleft()
        self.q2.append(the_top)
        for _ in range(self.size):
            self.q1.append(self.q2.popleft())
        return the_top

    def empty(self) -> bool:
        if not self.q1:
            return True
        else:
            return False


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
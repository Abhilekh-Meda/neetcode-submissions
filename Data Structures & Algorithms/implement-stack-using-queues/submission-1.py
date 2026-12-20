from collections import deque

class MyStack:

    def __init__(self):
        self.qs = {True: deque(), False: deque()}
        self.cur = True
        self.size = 0

    def push(self, x: int) -> None:
        if self.size == 0:
            self.qs[self.cur].append(x)
        else:
            self.qs[not self.cur].append(x)
            for _ in range(self.size):
                self.qs[not self.cur].append(self.qs[self.cur].popleft())
            self.cur = not self.cur
        self.size += 1

    def pop(self) -> int:
        popped = self.qs[self.cur].popleft()
        self.size -= 1
        return popped

    def top(self) -> int:
        return self.qs[self.cur][0]

    def empty(self) -> bool:
        if self.size == 0:
            return True
        return False


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
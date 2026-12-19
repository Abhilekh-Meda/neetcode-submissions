class Page:

    def __init__(self, url: str):
        self.url = url
        self.next = None
        self.prev = None

class BrowserHistory:

    def __init__(self, homepage: str):
        self.homepage = Page(homepage)
        self.curr = self.homepage

    def visit(self, url: str) -> None:
        new_page = Page(url)
        self.curr.next = new_page
        new_page.prev = self.curr
        self.curr = new_page 

    def back(self, steps: int) -> str:
        curr = self.curr
        count = 0
        while curr.prev and count < steps:
            curr = curr.prev
            count += 1
        self.curr = curr
        return curr.url

    def forward(self, steps: int) -> str:
        curr = self.curr
        count = 0
        while curr.next and count < steps:
            curr = curr.next
            count += 1
        self.curr = curr
        return curr.url


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)
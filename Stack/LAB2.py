class BrowserHistory:
    def __init__(self):
        self.stack = []
        self.capacity = 10

    def visitPage(self, url):
        if len(self.stack) >= self.capacity:
            print("History Full!")
        else:
            self.stack.append(url)
            print(f"Visited  → {url}")

    def goBack(self):
        if len(self.stack) <= 1:
            print("Cannot go back")
        else:
            self.stack.pop()
            print(f"Went Back → now on: {self.stack[-1]}")

    def currentPage(self):
        if not self.stack:
            print("No page open")
        else:
            print(f"Current Page → {self.stack[-1]}")


# ── Test Case ──
b = BrowserHistory()
b.visitPage("Page A")
b.visitPage("Page B")
b.visitPage("Page C")
b.goBack()                  # Back from C → B
b.currentPage()             # Should show B
b.goBack()                  # Back from B → A
b.currentPage()             # Should show A
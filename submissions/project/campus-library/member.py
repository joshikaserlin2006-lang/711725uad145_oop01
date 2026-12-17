
class Member:
    def __init__(self, name, limit=3):
        self.name = name
        self.limit = limit
        self.borrowed = []

    def can_borrow(self):
        return len(self.borrowed) < self.limit

    def record(self, item):
        self.borrowed.append(item)

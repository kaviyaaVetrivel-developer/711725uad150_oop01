class Item:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def describe(self):
        return f"{self.title} by {self.author}"

    def borrow(self):
        return True

    def loan_days(self):
        return 14

    def __str__(self):
        return self.describe()

    def __eq__(self, other):
        if not isinstance(other, Item):
            return NotImplemented
        return (
            type(self) is type(other)
            and self.title == other.title
            and self.author == other.author
        )

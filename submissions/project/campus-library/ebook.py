from item import Item


class EBook(Item):
    def __init__(self, title, author, file_size):
        super().__init__(title, author)
        self.file_size = file_size

    def describe(self):
        return f"{self.title} by {self.author} (e-book, {self.file_size} MB)"

    def borrow(self):
        return True

    def loan_days(self):
        return 7

    def __repr__(self):
        return f"EBook({self.title!r}, {self.author!r}, {self.file_size!r})"

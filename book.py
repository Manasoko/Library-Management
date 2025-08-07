class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.isAvailable = True

    def __str__(self):
        return self.title + " " + self.author + " " + self.isbn

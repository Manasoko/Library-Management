from book import Book

class Library:
    def __init__(self):
        self.books = [
            Book(title="To Kill a Mockingbird", author="Harper Lee", isbn="978-0061120084"),
            Book(title="1984", author="George Orwell", isbn="978-0451524935"),
            Book(title="The Great Gatsby", author="F. Scott Fitzgerald", isbn="978-0743273565"),
            Book(title="Pride and Prejudice", author="Jane Austen", isbn="978-0141439518"),
            Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="978-0618260300"),
            Book(title="A Tale of Two Cities", author="Charles Dickens", isbn="978-0451528650"),
            Book(title="The Catcher in the Rye", author="J.D. Salinger", isbn="978-0316769174"),
            Book(title="Moby Dick", author="Herman Melville", isbn="978-1503280786"),
            Book(title="Frankenstein", author="Mary Shelley", isbn="978-0486282114"),
            Book(title="The Little Prince", author="Antoine de Saint-Exupéry", isbn="978-0156013987")
        ]

    def get_books(self):
        for book in self.books:
            if book.isAvailable:
                print(book.title)

    def borrow_book(self, user, title):
        for book in self.books:
            if book.title == title:
                if not book.isAvailable:
                    print("This book has been borrowed")
                user_limits = user.get_limits()
                if user_limits > len(user.books_borrowed):
                    if book in user.books_borrowed:
                        print("You have borrowed this book")
                        return
                    user.books_borrowed.append(book)
                    book.isAvailable = False
                    print("Here is the book. Bring it back in 3 days")
                else:
                    print("You have exceeded your limits")
        print("This book is not in the library.")



    def return_book(self, title, user):
        for book in self.books:
            if book.title == title:
                if book in user.books_borrowed:
                    book.isAvailable = True
                    user.books_borrowed.remove(book)
                    print("Book returned")
                    return
                else:
                    print("You haven't borrowed this book")
                    return
        print("This book is not in the library.")

    def add_book(self, user):
        if user.status == "teacher":
            title = input("Enter book title: \n")
            author = input("Enter book author: \n")
            isbn = input("Enter book isbn: \n")
            self.books.append(Book(title=title, author=author, isbn=isbn))
            print(f"{title} has been added to the library")
        else:
            print("You are not authorized to do that")
            return

    def remove_book(self, user):
        if user.status == "teacher":
            title = input("Enter book title: \n")
            for book in self.books:
                if book.title == title:
                    self.books.remove(book)
                    print(f"{title} has been removed from the library")
        else:
            print("You are not authorized to do that")
            return
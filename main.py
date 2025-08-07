from user import Student, Teacher
from library import Library

library = Library()
user_1 = Student("John", "123456", grade=2)
user_2 = Student("Johan", "12346", grade=3)
user_3 = Teacher("Rick", "22789")

library_opened = True

while library_opened:
    print("Welcome to Library Management")
    print(f"1. {user_1}"
          f"\n2. {user_2}"
          f"\n3. {user_3}")
    user = input("Pick any of these profiles")

    user_actions = input("Enter your actions: \n"
                         "1.Get Books \n"
                         "2.Add Books \n"
                         "3.Delete Books \n"
                         "4.Borrow Books \n"
                         "5.Return Books \n"
                         "6.Exit Library \n")
    if user_actions == "1":
        library.get_books()
    elif user_actions == "2":
        library.add_book(user)
    elif user_actions == "3":
        library.remove_book(user)
    elif user_actions == "4":
        title = input("Enter book title: \n")
        library.borrow_book(user, title)
    elif user_actions == "5":
        title = input("Enter book title: \n")
        library.return_book(title, user)
    elif user_actions == "6":
        library_opened = False

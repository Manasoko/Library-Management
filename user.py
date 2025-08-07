class User:
    def __init__(self, name, school_id):
        self.name = name
        self.school_id = school_id
        self.books_borrowed = []



class Student(User):
    def __init__(self, name, school_id, grade):
        self.limits = 3
        self.status = "student"
        super().__init__(name, school_id)

    def get_limits(self):
        return self.limits

class Teacher(User):
    def __init__(self, name, school_id):
        self.limits = 5
        self.status = "teacher"
        super().__init__(name, school_id)

    def get_limits(self):
        return self.limits

class Student:
    college = "ABC College"

    @classmethod
    def show_college(cls):
        print(cls.college)

    @staticmethod
    def greet():
        print("Welcome Student")

Student.show_college()
Student.greet()
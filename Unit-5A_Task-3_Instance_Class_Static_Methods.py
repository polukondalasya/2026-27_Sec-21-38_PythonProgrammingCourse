# Instance, Class, and Static Methods

class Student:
    school = "ABC School"   # Class variable

    def __init__(self, name):
        self.name = name

    # Instance Method
    def show_name(self):
        print("Student Name:", self.name)

    # Class Method
    @classmethod
    def show_school(cls):
        print("School Name:", cls.school)

    # Static Method
    @staticmethod
    def greet():
        print("Welcome Students!")

# Create object
s1 = Student("Ravi")

# Call methods
s1.show_name()      # Instance Method
Student.show_school()  # Class Method
Student.greet()        # Static Method
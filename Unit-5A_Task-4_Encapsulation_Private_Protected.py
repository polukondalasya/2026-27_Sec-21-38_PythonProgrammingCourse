class Student:
    def __init__(self, name, marks):
        self.name = name          # Public variable
        self._marks = marks       # Protected variable
        self.__grade = "A"        # Private variable

    def show_details(self):
        print("Name:", self.name)
        print("Marks:", self._marks)
        print("Grade:", self.__grade)

# Create object
s1 = Student("Ravi", 90)

# Access public variable
print("Public:", s1.name)

# Access protected variable
print("Protected:", s1._marks)

# Access private variable through method
s1.show_details()
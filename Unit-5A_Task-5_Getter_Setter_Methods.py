class Student:
    def __init__(self):
        self.__marks = 0   # Private variable

    # Getter method
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):
        self.__marks = marks

# Create object
s1 = Student()

# Set value using setter
s1.set_marks(95)

# Get value using getter
print("Marks:", s1.get_marks())
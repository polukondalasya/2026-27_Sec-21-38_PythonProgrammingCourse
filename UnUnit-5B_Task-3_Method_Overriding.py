class Parent:
    def show(self):
        print("This is Parent class method")

class Child(Parent):
    def show(self):
        print("This is Child class method")

# Create object
c = Child()

# Call overridden method
c.show()
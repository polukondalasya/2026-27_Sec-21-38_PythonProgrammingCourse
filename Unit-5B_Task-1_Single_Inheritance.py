class Parent:
    def show_parent(self):
        print("This is Parent class")

class Child(Parent):
    def show_child(self):
        print("This is Child class")

# Create object of Child
c = Child()

# Access parent and child methods
c.show_parent()
c.show_child()
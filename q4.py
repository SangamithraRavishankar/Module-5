class Parent:
    def __init__(self, name):
        self.name = name

    def getName(self):
        return self.name


class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def getAge(self):
        return self.age


class Grandchild(Child):
    def __init__(self, name, age, location):
        super().__init__(name, age)
        self.location = location

    def getLocation(self):
        return self.location


# Input
name = input("Enter Name: ")
age = int(input("Enter Age: "))
location = input("Enter Location: ")

# Create instance of Grandchild
person = Grandchild(name, age, location)

# Output
print("\n--- Person Details ---")
print(f"Name     : {person.getName()}")
print(f"Age      : {person.getAge()}")
print(f"Location : {person.getLocation()}")

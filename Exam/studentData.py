class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll)
        print("Marks:", self.marks)

# Creating object using user input
name = input("Enter Name: ")
roll = int(input("Enter Roll Number: "))
marks = float(input("Enter Marks: "))

# Object creation
s1 = Student(name, roll, marks)

# Display data
print("\nStudent Details:")
s1.display()
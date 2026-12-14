class Student:
    def get_name(self):
        self.name = input("Enter Name: ")

class Marks:
    def get_marks(self):
        self.marks = int(input("Enter Marks: "))

class Result(Student, Marks):
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

r = Result()
r.get_name()
r.get_marks()
r.display()
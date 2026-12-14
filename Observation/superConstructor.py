class Person:
    def __init__(self, name):
        self.name = name

class Employee(Person):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)

name = input("Enter Name: ")
salary = float(input("Enter Salary: "))

emp = Employee(name, salary)
emp.display()
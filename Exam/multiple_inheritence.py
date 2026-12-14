
class Addition:
    def add(self, a, b):
        return a + b

class Multiplication:
    def multiply(self, a, b):
        return a * b

class Calculator(Addition, Multiplication):
    def display(self, a, b):
        print("Addition:", self.add(a, b))
        print("Multiplication:", self.multiply(a, b))

c = Calculator()

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

c.display(a, b)
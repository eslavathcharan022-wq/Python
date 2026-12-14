
class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

class AdvancedCalculator(Calculator):
    def __init__(self, a, b):
        super().__init__(a, b)

    def display(self):
        print("Addition (using super):", super().add())

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

obj = AdvancedCalculator(a, b)
obj.display()
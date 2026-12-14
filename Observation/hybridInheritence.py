class A:
    def get_values(self):
        self.a = int(input("Enter First Number: "))
        self.b = int(input("Enter Second Number: "))

class B(A):
    def add(self):
        self.addition = self.a + self.b

class C(A):
    def multiply(self):
        self.multiplication = self.a * self.b

class D(B, C):
    def display(self):
        print("Addition:", self.addition)
        print("Multiplication:", self.multiplication)

obj = D()
obj.get_values()
obj.add()
obj.multiply()
obj.display()
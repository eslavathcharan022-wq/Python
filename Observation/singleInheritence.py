class Numbers:
    def get_data(self):
        self.a = int(input("Enter First Number: "))
        self.b = int(input("Enter Second Number: "))

class Arithmetic(Numbers):
    def operations(self):
        print("Addition:", self.a + self.b)
        print("Subtraction:", self.a - self.b)
        print("Multiplication:", self.a * self.b)
        print("Division:", self.a / self.b)

obj = Arithmetic()
obj.get_data()
obj.operations()
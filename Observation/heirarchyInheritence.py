class Number:
    def get_number(self):
        self.num = int(input("Enter a Number: "))

class Square(Number):
    def calculate_square(self):
        print("Square:", self.num * self.num)

class Cube(Number):
    def calculate_cube(self):
        print("Cube:", self.num * self.num * self.num)


s = Square()
s.get_number()
s.calculate_square()

c = Cube()
c.get_number()
c.calculate_cube()
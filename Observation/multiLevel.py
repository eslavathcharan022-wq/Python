class Number:
    def get_number(self):
        self.num = int(input("Enter a Number: "))

class Square(Number):
    def find_square(self):
        self.square = self.num * self.num

class Cube(Square):
    def find_cube(self):
        self.cube = self.num * self.num * self.num

    def show(self):
        print("Number:", self.num)
        print("Square:", self.square)
        print("Cube :",self.cube)

obj = Cube()
obj.get_number()
obj.find_square()
obj.find_cube()
obj.show()
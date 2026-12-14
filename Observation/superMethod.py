class Shape:
    def area(self):
        print("Area Calculation")

class Circle(Shape):
    def area(self):
        super().area()
        radius = float(input("Enter Radius: "))
        print("Area of Circle:", 3.14 * radius * radius)

obj = Circle()
obj.area()
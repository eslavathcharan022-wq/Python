class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum+=val
        print("sum of the marks:",sum)
        print("average of the marks:",sum/3)

name = input("enter the name:")

marks = []
for i in range(3):
    n = int(input())
    marks.append(n)

s = Student(name,marks)
s.get_avg()

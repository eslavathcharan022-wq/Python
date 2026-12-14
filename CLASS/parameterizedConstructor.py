class Person:
    def __init__(self,name,initial):
        print("parameterized constructor.")
        self.name = name
        self.initial = initial
    def get_name(self):
        return self.initial +" "+self.name
    
name = input("enter the name:");
initial = input("enter the initial:")
p1 = Person(name,initial);  
print("Full Name:",p1.get_name())     
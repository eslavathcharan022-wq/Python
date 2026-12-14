class Student:
    def get_data(self):
        self.roll = int(input("Enter Roll No: "))
        self.name = input("Enter Name: ")
        self.marks = float(input("Enter Marks: "))
        self.branch = input("Enter the branch:")
        self.college = input("Enter the college name:")
        self.address = input("Enter the address:")

    def display(self):
        print("\n--- Student Details ---")
        print("Roll No:", self.roll)
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Branch:",self.branch)
        print("College:",self.college)
        print("Address:",self.address)

# Main Program
s = Student()
s.get_data()
s.display()
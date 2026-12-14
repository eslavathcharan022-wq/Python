# name = "charan"
# pin = 22
# marks = 22.54
# spass = True


# print(name)
# print(pin)
# print(marks)
# print(spass)


# print(type(name))
# print(type(pin))
# print(type(marks))
# print(type(spass))


# age = int(input("Enter your age: "))
# print(age)

# n1 = input("Enter first number: ")
# n2 = input("Enter second number: ")

# print(n1 + n2)

# #operators

# print(10 + 5)
# print(10 - 5)
# print(10 * 5)
# print(10 / 3)
# print(10 // 3)
# print(10 % 3)

# print(10 ** 3)

# print(10 > 5)
# print(10 < 5)
# print(10 >= 5)
# print(10 <= 5)
# print(10 == 5)
# print(10 != 5)

# print(10 > 5 and 10 < 5)
# print(10 > 5 or 10 < 5)
# print(not 10 > 5)

# print(10 & 5)
# print(10 | 5)
# print(10 ^ 5)
# print(~10)
# print(10 << 2)
# print(10 >> 2)  

# p = float(input("principal amount: "))
# r = float(input("rate of interest: "))
# t = float(input("time in years: "))

# print("Simple Interest is: ", (p * r * t) / 100)


#Day - 1
#task 1

# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# branch = input("Enter your branch: ")
# cgpa = float(input("Enter your CGPA: "))

# print("Name: ", name)
# print("Age: ", age)
# print("Branch: ", branch)
# print("CGPA: ", cgpa)

# print(type(name))
# print(type(age))
# print(type(branch))
# print(type(cgpa))


# # Task 2

# n1 = int(input("Enter first number: "))
# n2 = int(input("Enter second number: "))

# print("Addition: ", n1 + n2)
# print("Subtraction: ", n1 - n2)
# print("Multiplication: ", n1 * n2)
# print("Division: ", n1 / n2)
# print("Floor division: ", n1 // n2)


# # Task 3

# length = float(input("Enter length of rectangle: "))
# breadth = float(input("Enter breadth of rectangle: "))

# print("Area of rectangle: ", length * breadth)

# # Task 4

# celsius = float(input("Enter temperature in Celsius: "))
# print("Temperature in Fahrenheit: ", (celsius * 9/5) + 32)

# # task 5

# digit = int(input("Enter a digit: "))

# temp = digit
# reverse = 0

# while temp > 0:
#     val = temp % 10
#     reverse = (reverse * 10) + val
#     temp = temp // 10

# print("Reverse of digits: ", reverse)


# Day - 2
# Task 1

# num = int(input("Enter a number: "))

# if num > 0:
#     print("Positive number")
# elif num < 0:
#     print("Negative number")
# else:
#     print("Zero")


# # Task 2

# num = int(input("Enter a number: "))

# if num >= 0:
#     if num % 2 == 0:
#         print("Even number")
#     else:
#         print("Odd number")
# else:
#     num = -num
#     if num % 2 == 0:
#         print("Even number")
#     else:
#         print("Odd number")


# # Task 3

# n1 = int(input("Enter a number1: "))
# n2 = int(input("Enter a number2: "))
# n3 = int(input("Enter a number3: "))

# if n1 >= n2 and n1 >= n3:
#     print("Largest number is: ", n1)
# elif n2 >= n1 and n2 >= n3:
#     print("Largest number is: ", n2)
# else:
#     print("Largest number is: ", n3)


# # Task 4

# marks = float(input("Enter your marks: "))

# if marks >= 0 and marks <= 100:
#     if marks >= 90:
#         print("Grade: A")
#     elif marks >= 80:
#         print("Grade: B")
#     elif marks >= 70:
#         print("Grade: C")
#     elif marks >= 60:
#         print("Grade: D")
#     else:
#         print("Grade: F")
# else:
#     print("Invalid marks entered. Please enter marks between 0 and 100.")

# # Task 5

# num = int(input("Enter a number: "))

# for i in range(1, 11):
#     print(num, "x", i, "=", num * i)

# # Task 6

# num = int(input("Enter a number: "))
# total = 0

# for i in range(1, num + 1):
#     total += i
# print(f"Sum of first {num} natural numbers is: {total}")

# # Task 7

# num = int(input("Enter a number: "))

# if num < 0:
#     print("Factorial is not defined for negative numbers")
# elif num == 0:
#     print("Factorial of 0 is: 1")
# else:
#     fact = 1
#     for i in range(1, num + 1):
#         fact *= i
#     print(f"Factorial of {num} is: {fact}")

# # Task 8

# num = int(input("Enter a number: "))
# count = 0
# temp = num

# if num == 0:
#     count = 1
# elif num < 0:
#     num = -num
#     temp = num

# while temp > 0:
#     temp //= 10
#     count += 1

# print(f"Number of digits in {num} is: {count}")

# # Task 9

# num = int(input("Enter a number: "))
# temp = num
# rev = 0

# if num < 0:
#     print("Negative numbers cannot be palindromes")
# else:
#     while temp > 0:
#         digit = temp % 10
#         rev = (rev * 10) + digit
#         temp //= 10

#     if num == rev:
#         print(f"{num} is a palindrome number")
#     else:
#         print(f"{num} is not a palindrome number")

# # Task 10

# num = int(input("Enter a number: "))
# is_prime = True

# if num <= 1:
#     is_prime = False
# else:
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             is_prime = False
#             break
# if(is_prime):
#     print(f"{num} is a prime number")
# else:
#     print(f"{num} is not a prime number")

# bonus - 1

# num = int(input("Enter a number: "))
# a = 0
# b = 1
# if num <= 0:
#     print("Please enter a positive integer")
# elif num == 1:
#     print(f"Fibonacci sequence up to {num}: {a}")
# elif num == 2:
#     print(f"Fibonacci sequence up to {num}: {a}, {b}")
# else:
#     print(f"Fibonacci sequence up to {num}: {a}, {b}", end=", ")
#     for i in range(2, num):
#         c = a + b
#         print(c, end=", ")
#         a = b
#         b = c

# # bonus - 2

# num = int(input("Enter a number: "))
# if num <= 0 or num > 100:
#     print("Please enter valid number between 1 and 100")
# else:
#     for i in range(1, num + 1):
#         is_prime = True
#         if i <= 1:
#             is_prime = False
#         else:
#             for j in range(2, int(i ** 0.5) + 1):
#                 if i % j == 0:
#                     is_prime = False
#                     break
#         if is_prime:
#             print(i, end=" ")

# # bonus - 3

# num = int(input("Enter a number: "))
# total = 0
# if num <= 0:
#     num = -num
#     temp = num

#     while temp > 0:
#         digit = temp % 10
#         if digit % 2 == 0:
#             total += digit
#         temp //= 10
# else:
#     temp = num
#     while temp > 0:
#         digit = temp % 10
#         if digit % 2 == 0:
#             total += digit
#         temp //= 10

# print(f"Sum of even digits in {num} is: {total}")
        
# Day - 3

# # Task - 1
# list1 = [1,2,4,3,6,5]

# print("Original list: ", list1)
# list1.sort()
# print("Sorted list: ", list1)
# print("Largest Element: ", list1[-1])


# # Task - 2

# list1 = [1,2,4,3,6,5]

# unique = sorted(set(list1))
# print("Original list: ", list1)
# if len(unique) >= 2:
#     print("Second largest element: ", unique[-2])
# else:
#     print("There is no second largest element in the list.")

# # Task - 3

# list1 = [1,2,4,3,6,5,5,3,7,5]

# set1 = set(list1)
# print("Original list: ", list1)
# print("Unique elements in the list: ", set1)

# # Task - 4

# list1 = [1,2,4,3,6,5]
# evenCount = 0
# oddCount = 0
# for i in list1:
#     if i % 2 == 0:
#         evenCount += 1
#     else:
#         oddCount += 1
# print("Even numbers count: ", evenCount)
# print("Odd numbers count: ", oddCount)

# # Task - 5

# list1 = [1,2,4,3,6,5]
# list2 = [3,4,5,6,7,8]

# print("Common elements in both lists: ", set(list1).intersection(set(list2)))

# # Task - 6

# list1 = [1,2,2,3,4,4,5,5,6,6,6]

# dict1 = {}

# for i in list1:
#     dict1[i] = dict1.get(i, 0) + 1
# print("Frequency of elements in the list: ", dict1)

# # Task - 7

# stringCharacter = "Hello World"
# dict1 = {}

# for i in stringCharacter:
#     dict1[i] = dict1.get(i, 0) + 1
# print("Character Frequency in the string: ", dict1)

# # Task - 8

# list1 = [1,2,3,4,5]
# list2 = [1,2,3,4,5]

# if sorted(list1) == sorted(list2):
#     print("Both list have equal and same elements.")
# else:
#     print("Both list do not have equal and same elements.")

# # Task - 9

# set1 = {1,2,3,4,5}
# set2 = {4,5,6,7,8}

# print("Union of both sets: ", set1.union(set2))
# print("Intersection of both sets: ", set1.intersection(set2))

# # Task - 10

# student_marks = {
#     "Alice": 85,
#     "Bob": 92,
#     "Charlie": 78,
#     "David": 90,
# }

# list1 = list(student_marks.values())
# total_marks = sum(list1)
# average_marks = total_marks / len(list1)

# print("Total Marks: ", total_marks)
# print("Average Marks: ", average_marks)


# # Bonus - 1

# list1 = [1,2,3,4,5]
# unique = sorted(set(list1))

# if len(unique) >= 3:
#     print("Third largest element: ", unique[-3])
# else:
#     print("There is no third largest element in the list.")

# # Bonus - 2

# stringCharacter = "Hello World"
# dict1 = {}

# for i in stringCharacter:
#     dict1[i] = dict1.get(i, 0) + 1

# for key, value in dict1.items():
#     if value == 1:
#         print(f"First non-repeating character: {key}")
#         break

# # Bonus - 3

# list1 = [1,2,3,4,5,5,3]
# dict1 = {}

# for i in list1:
#     dict1[i] = dict1.get(i, 0) + 1

# for key, value in dict1.items():
#     if value == 1:
#         print(key, end=" ")

# # challenge

# s = "Programming"

# dict1 = {}

# for i in s:
#     dict1[i] = dict1.get(i, 0) + 1

# max = 0

# for key, value in dict1.items():
#     if value > max:
#         max = value

# for key, value in dict1.items():
#     if value == max:
#         print(key,end=" ")


# Day - 4

# Task - 1

# def even_odd(num):
#     num = abs(num)
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"

# print(even_odd(10))

# # Task - 2

# def factorial(num):
#     if num < 0:
#         return "Factorial is not defined for negative numbers"
#     elif num == 0:
#         return 1
#     else:
#         fact = 1
#         for i in range(1, num + 1):
#             fact *= i
#         return fact

# print(factorial(5))

# # Task - 3

# def largest(n1, n2, n3):
#     if n1 >= n2 and n1 >= n3:
#         return n1
#     elif n2 >= n1 and n2 >= n3:
#         return n2
#     else:
#         return n3

# print(largest(10, 20, 30))

# # Task - 4

# cube = lambda x: x ** 3
# print(cube(3))

# # Task - 5

# list1 = [1, 2, 3, 4, 5]
# even = list(filter(lambda x: x % 2 == 0, list1))
# print("Even numbers in the list: ", even)

# # Task - 6

# list1 = [x ** 2 for x in range(1, 11)]
# print(list1)

# # Task - 7

# list1 = ["charan","teja","sai","Ram"]
# four_characters = list(filter(lambda x: len(x) >= 4, list1))
# print(four_characters)

# # Task - 8

# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]

# common_elements = list(filter(lambda x: x in list2, list1))
# print(common_elements)

# # challenge - 1

# def find_even_numbers(num_list):
#     even_numbers = list(x for x in num_list if x%2 == 0)
#     return even_numbers

# print(find_even_numbers([1, 2, 3, 4, 5, 6]))

# #challenge - 2

# def square(num_list):
#     square_list = list(map(lambda x: x ** 2, num_list))
#     return square_list

# print(square([1, 2, 3, 4, 5]))

# #challenge - 3

# def frequency(text):
#     dict1 = {}

#     for i in text:
#         dict1[i] = dict1.get(i,0)+1
    
#     return dict1

# print(frequency("banana"))


# Day - 5

# Task - 1

# try:
#     a = int(input("Enter num1:"))
#     b = int(input("Enter num2:"))

#     result = a/b
#     print(result)
# except ZeroDivisionError:
#     print("Can't divide by zero")
# except ValueError:
#     print("enter the valid numbers.")
# finally:
#     print("successfully completed the operation.")

# # Task - 2

# with open("student.txt","w") as file:
#     i = 1
#     while i <= 5:
#         name = input("enter the name:")
#         file.write(f"{name}\n")
#         i += 1
# print("successfully entered the names")

# # Task - 3

# with open("student.txt","r") as file:
#     while True:
#         data = file.readline()
#         if not data:
#             break
#         print(data,end="")

# print("Successfully retrive the data.")

# # Task - 4 

# with open("student.txt","r") as file:
#     data = file.read()
#     count = data.split()
    
#     print("No.of words are:", len(count))

# # Task - 5

# file_name = "student_notes.txt"

# def add_note():
#     note = input("enter the note:")
#     if not note.strip():
#         print("Empty note.")
#         return
#     with open(file_name,"a") as file:
#         file.write(note+"\n")
#     print("note added successfully.")

# def display_notes():
#     print("----your notes----")

#     try:
#         with open(file_name,"r") as file:
#             line_number = 1

#             while True:
#                 line = file.readline()
#                 if not line.strip():
#                     break
#                 print(f"{line_number}. {line}")
#                 line_number += 1
            
#             if line_number == 1:
#                 print("No notes are exits.")

#     except Exception:
#         print("No notes file found.")
#     print("-------------")
    
# def main():
#     while True:
#         print("\nStudent notes manager")
#         print("1. Add/Append a note")
#         print("2. Display all notes")
#         print("3. Exit")

#         choice = input("enter the choice:")
#         if choice == "1":
#             add_note()
#         elif choice == "2":
#             display_notes()
#         elif choice == "3":
#             print("Goodbye!")
#             break
#         else:
#             print("Enter the valid choice.")

# if __name__ == "__main__":
#     main()


# challenge

# file_name = "marks.txt"
# pass_marks = 40.0

# def get_grade(mark):
#     if mark >= 90:
#         return "A"
#     elif mark >= 75:
#         return "B"
#     elif mark >= 60:
#         return "C"
#     elif mark >= 40:
#         return "D"
#     else:
#         return "F"

# def save_records():
#     print("enter 5 student records:")
#     with open(file_name,"w") as file:
#         count = 1
#         while count <= 5:
#             name = input(f"enter the student {count} name :").strip()
#             if not name:
#                 print("Name cannot be empty.")
#                 continue
#             try:
#                 marks = float(input(f"Enter the mark for {name}"))
#                 if marks>=0 and marks <= 100:
#                     file.write(f"{name},{marks}\n")
#                     count += 1
#                 else:
#                     print("please enter the valid marks.")
#             except ValueError:
#                 print("Invalid input.")
#     print(f"All 5 marks are saved to {file_name}")


# def analyze_records():
#     records = []
#     try:
#         with open(file_name, "r") as file:
#             while True:
#                 line = file.readline()
#                 if not line:
#                     break
#                 parts = line.strip().split(",")
#                 if len(parts) == 2:
#                     name = parts[0]
#                     mark = float(parts[1])
#                     records.append((name,mark))

#         if not records:
#             print("the file is empty.")
#             return
        
#         marks = [mark for _, mark in records]
#         total = sum(marks)
#         average = total/len(marks)
#         highest = max(marks)
#         lowest = min(marks)

#         unique_sorted_marks = sorted(set(marks), reverse = True)
#         # second_highest = unique_sorted_marks[1] if len(unique_sorted_marks) > 1 else None

#         high = float('-inf')
#         second_highest = float('-inf')
#         for mark in marks:
#             if mark > high:
#                 second_highest = high
#                 high = mark
#             elif mark > second_highest and mark < high:
#                 second_highest = mark
#         passed_count = sum(1 for mark in marks if mark >= pass_marks)
#         failed_count = len(marks) - passed_count

#         print("\n------ Student Marks Report --------")
#         print(f"{'Student Name' : <18} {'Mark' : >8} {'Grade' :>8}")
#         print("-" * 38)
#         for name, mark in records:
#             grade = get_grade(mark)
#             print(f"{name:<18} {mark:>8.2f} {grade:>8}")
        
#         print("-------Summary Statistics-------")
#         print(f"Total Marks : {total:.2f}")
#         print(f"Average Marks: {average:.2f}")
#         print(f"Highest Mark: {highest:.2f}")
#         if second_highest != float('-inf'):
#             print(f"Second Highest: {second_highest:.2f}")
#         else:
#             print("2nd Highest : N/A")
#         print(f"Lowest Mark: {lowest:.2f}")
#         print(f"passed (>={pass_marks:.0f}) : {passed_count}")
#         print(f"failed (<{pass_marks:.0f})  : {failed_count}")
#         print("---------------------------")

#     except FileNotFoundError:
#         print(f"Error : {file_name} not found.")

# def main():
#     save_records()
#     analyze_records()

# if __name__ == "__main__":
#     main()
    

# Day - 7

# Task - 1
# class Student:
#     def __init__(self,name, roll_no, marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.marks = marks
    
#     def display(self):
#         print(f"Name: {self.name}")
#         print(f"Roll_NO: {self.roll_no}")
#         print(f"Marks: {self.marks}")

# name = input("Enter the name: ")
# roll_no = int(input("Enter the roll_no: "))
# marks = float(input("Enter the marks: "))
# s1 = Student(name,roll_no,marks)
# s1.display()

# # Task - 2

# class BankAccount:
#     def __init__(self,account_holder,balance):
#         self.account_holder = account_holder
#         self.balance = balance
    
#     def deposit(self, amount):
#         if amount <= 0:
#             print("Invalid amount to deposit.")
#         else:
#             self.balance += amount
#             print(f"Deposited {amount} successfully.")

#     def withdraw(self, amount):
#         if amount <= 0:
#             print("Invalid deposit amount.")

#         elif self.balance >= amount:
#             self.balance -= amount
#             print(f"withdraw of {amount} is successful")
#         else:
#             print("No sufficient funds available.")

#     def display_balance(self):
#         print(f"Current Balance is {self.balance}") 

# b1 = BankAccount(101, 500)
# b1.deposit(500)
# b1.withdraw(700)
# b1.display_balance()
# b1.withdraw(900)       

# # Task - 3

# class Employee:
#     def __init__(self, name, salary, department):
#         self.name = name
#         self.salary = salary
#         self.department = department
    
#     def employee_details(self):
#         print(f"Employee Name: {self.name}")
#         print(f"Employee Salary: {self.salary}")
#         print(f"Employee Department: {self.department}")
    
#     def annual_salary(self):
#         annualSalary = self.salary * 12
#         print(f"Total annual salary is {annualSalary}")

# name = input("Enter the name: ")
# salary = float(input("Enter the salary: "))
# department = input("Enter the department: ")

# e = Employee(name,salary,department)
# e.employee_details()
# e.annual_salary()

# Bonus - 1

# class Book:
#     def __init__(self, title, author, available):
#         self.title = title
#         self.author = author
#         self.available = available

#     def display_details(self):
#         print(f"Book Name: {self.title}")
#         print(f"Author of the book: {self.author}")
#         print(f"Is book available: {self.available}")

#     def borrow_book(self):
#         if self.available:
#             print(f"{self.title} is borrowed.")
#             self.available = False
#         else:
#             print("Book is not available.")
    
#     def return_book(self):
#         if not self.available:
#             self.available = True
#             print(f"{self.title} is returned successfully.")
#         else:
#             print(f"{self.title} is already available.")
    
#     def display_status(self):
#         if self.available:
#             print(f"The {self.title} book is available.")
#         else:
#             print(f"{self.title} book is not available.")

# b1 = Book("Chemistry","charan",False)
# b2 = Book("Physics","Teja",True)

# b1.display_details()
# b1.borrow_book()
# b1.return_book()
# b1.borrow_book()
# b1.display_status()

# b2.display_details()
# b2.return_book()
# b2.borrow_book()
# b2.display_status()
        

# Day - 8

# Task

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
    
#     def display_details(self):
#         print(f"Employee Name: {self.name}")
#         print(f"Employee Salary: {self.salary}")
    

# class Developer(Employee):
#     def __init__(self, name, salary, programming_language):
#         super().__init__(name, salary)
#         self.programming_language = programming_language
    
#     def display_details(self):
#         super().display_details()
#         print(f"Programming_Language: {self.programming_language}")
        
        

# name = input("Employee Name:")
# salary = float(input("Salary: "))
# programming_language = input("Programming Language: ")
# b = Developer(name,salary,programming_language)
# b.display_details()


#Day - 9
# Task - 1

# class Shape:
#     def area(self):
#         return 0

# class Circle(Shape):
#     def area(self):
#         radius = float(input("Enter the radius."))
#         return 3.14 * radius * radius

# class Rectangle(Shape):
#     def area(self):
#         length = float(input("Enter the length: "))
#         breadth = float(input("Enter the breadth: "))
#         return length*breadth

# s = Shape()
# print("Area of the Shape: ",s.area())

# c = Circle()
# print("Area of the Circle: ",c.area())

# r = Rectangle()
# print("Area of the rectangle: ",r.area())


# # Task - 2

# class Payment:
#     def pay(self):
#         print("Payment Parent class.")
# class UPIPayment(Payment):
#     def pay(self):
#         print("UPIPayment class.")
# class CardPayment(Payment):
#     def pay(self):
#         print("CardPayment class.")
# class CashPayment(Payment):
#     def pay(self):
#         print("CashPayment class.")

# modes = [Payment(), UPIPayment(), CardPayment(), CashPayment()]

# for obj in modes:
#     obj.pay()

# # Task - 3

# class EmailNotification:
#     def send_notification(self):
#         print("notification sent with email.")
# class SMSNotification:
#     def send_notification(self):
#         print("notification sent with sms.")
# class PushNotification:
#     def send_notification(self):
#         print("notification sent with push.")

# def notify(obj):
#     obj.send_notification()

# e = EmailNotification()
# s = SMSNotification()
# p = PushNotification()

# notify(e)
# notify(s)
# notify(p)

# Day - 10

# Task - 1

# class Student:
#     def __init__(self):
#         self.__marks = 0
    
#     def update(self):
#         marks = float(input("Enter the marks (0-100): "))

#         if marks<0 or marks>100 :
#             print("Invalid marks. Marks should be between 0-100.")
#             return False
#         else:
#             self.__marks = marks
#             return True
    
#     def display(self):
#         print(f"Marks : {self.__marks}")

# s = Student()

# print("Update Successful: ",s.update())
# s.display()

# # Task - 2

# class BankAccount:
#     def __init__(self,balance):
#         if balance <= 0:
#             print("Invalid Balance")
#         else:
#             self.__balance = balance
    
#     def deposit(self,amount):
#         if amount <= 0:
#             print("Invalid amount.")
#         else:
#             self.__balance += amount
#             print(f"Balance: {self.__balance}")
    
#     def withdraw(self,amount):
#         if amount<=0 or amount > self.__balance:
#             print("Invalid amount to withdraw.")
#         else:
#             self.__balance -= amount
#             print(f"Balance: {self.__balance}")
    
#     def get_balance(self):
#         return self.__balance

# b = BankAccount(1000)
# b.deposit(500)
# b.withdraw(100)
# print("Current Balance: ",b.get_balance())


# #Task - 3

# from abc import ABC,abstractmethod
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Circle(Shape):
#     def area(self):
#         radius = float(input("Enter the radius of the circle: "))
        
#         return 3.14 * radius * radius

# class Rectangle(Shape):
#     def area(self):
#         length = float(input("Enter the length: "))
#         breadth = float(input("Enter the breadth: "))

#         return length * breadth

# c = Circle()
# r = Rectangle()

# print("Area of the circle: ",c.area())
# print("Area of the rectangle: ",r.area())
    
# Day - 11
# Task - 1

# class Processor:
#     def __init__(self,brand,speed):
#         self.brand = brand
#         self.speed = speed
    
#     def processor_details(self):
#         print(f"Processor Brand: {self.brand}")
#         print(f"Processor Speed: {self.speed}")

# class Laptop:
#     def __init__(self,laptop_name,processor_brand,speed):
#         self.laptop_name = laptop_name
#         self.processor = Processor(processor_brand, speed)
    
#     def laptop_details(self):
#         print(f"Laptop Name: {self.laptop_name}")
#         # print(f"Processor Name: {self.processor.brand}")
#         # print(f"Speed: {self.processor.speed}")
#         self.processor.processor_details()

# laptop_name = input("Enter the laptop name: ")
# processor_brand = input("Enter processor brand: ")
# speed = input("Enter the speed: ")
# l = Laptop(laptop_name,processor_brand,speed)
# l.laptop_details()

# # Task - 2

# class Student:
#     def __init__(self,name,roll_number):
#         self.name = name
#         self.roll_number = roll_number
#     def student_details(self):
#         print(f"Student Name: {self.name}")
#         print(f"Student Roll_Number: {self.roll_number}")
    
    
# class College:
#     def __init__(self,student):
#         self.student = student
#     def display(self):
#         self.student.student_details()

# s1 = Student("charan","26075A0502")
# s2 = Student("Teja","26075A0501")

# c1 = College(s1)
# c2 = College(s2)

# c1.display()
# c2.display()

# s1.student_details()
# s2.student_details()

# # Task - 3

# class LLMModel:
#     def __init__(self, model_name="GPT", version="1.0"):
#         self.model_name = model_name
#         self.version = version

#     def display_model(self):
#         print(f"Model: {self.model_name}")
#         print(f"Version: {self.version}")

#     def generate_response(self, question, context):
#         if not context:
#             return "No relevant information found in the knowledge database."

#         formatted_info = " and\n".join(doc[0].lower() + doc[1:] if i > 0 else doc for i, doc in enumerate(context))
#         return f"According to my knowledge database,\n{formatted_info}."


# class VectorDatabase:
#     def __init__(self):
#         self.__documents = []

#     def add_document(self, document):
#         if not isinstance(document, str) or not document.strip():
#             print("Error: Cannot add an empty document.")
#             return False

#         clean_doc = document.strip()

#         if any(existing.lower() == clean_doc.lower() for existing in self.__documents):
#             print(f"Duplicate ignored: '{clean_doc}'")
#             return False

#         self.__documents.append(clean_doc)
#         return True

#     def search(self, keyword):
#         if not keyword or not keyword.strip():
#             return []

#         query = keyword.strip().lower()
#         return [doc for doc in self.__documents if query in doc.lower()]

#     def display_documents(self):
#         print("Available Documents:")
#         if not self.__documents:
#             print("No documents available.")
#             return

#         for idx, doc in enumerate(self.__documents, start=1):
#             print(f"{idx}. {doc}")


# class AIAgent:
#     def __init__(self, agent_name, database):
#         self.agent_name = agent_name
#         self.llm = LLMModel("GPT", "1.0")
#         self.database = database

#     def display_agent_info(self):
#         print(f"Agent Name: {self.agent_name}\n")
#         self.llm.display_model()

#     def _extract_keywords(self, question):
#         stop_words = {
#             "what", "is", "are", "was", "were", "the", "a", "an",
#             "in", "on", "of", "for", "to", "how", "does", "do",
#             "can", "you", "tell", "me", "about", "explain", "define"
#         }
#         cleaned = "".join(ch if ch.isalnum() or ch.isspace() else " " for ch in question.lower())
#         keywords = [word for word in cleaned.split() if word not in stop_words]
#         return keywords if keywords else cleaned.split()

#     def answer_question(self, question):
#         if not question or not question.strip():
#             print("\nPlease enter a valid question.")
#             return

#         print("\nSearching knowledge database...\n")
#         keywords = self._extract_keywords(question)

#         matched_docs = []
#         for kw in keywords:
#             results = self.database.search(kw)
#             for doc in results:
#                 if doc not in matched_docs:
#                     matched_docs.append(doc)

#         print("Search Results:")
#         if not matched_docs:
#             print("No relevant information found")
#             print("\nAI Response:")
#             print("No relevant information found.")
#             return

#         for idx, doc in enumerate(matched_docs, start=1):
#             print(f"{idx}. {doc}")

#         response = self.llm.generate_response(question, matched_docs)
#         print("\nAI Response:")
#         print(response)


# if __name__ == "__main__":
#     print("===== AI ASSISTANT SYSTEM =====\n")

#     vector_db = VectorDatabase()

#     initial_documents = [
#         "Python is a programming language",
#         "Java is an object oriented language",
#         "Machine Learning is a subset of AI",
#         "Deep Learning uses neural networks",
#         "Python supports object oriented programming"
#     ]

#     for doc in initial_documents:
#         vector_db.add_document(doc)

#     agent = AIAgent("MyAI", vector_db)

#     agent.display_agent_info()
#     print()
#     vector_db.display_documents()

#     while True:
#         user_question = input("\nEnter your question (or type 'exit' to quit): ")
#         if user_question.strip().lower() == "exit":
#             break
#         if not user_question.strip():
#             print("Please enter a question.")
#             continue

#         agent.answer_question(user_question)
#         print("\n===== END =====")


# Day - 12

import random
print(random.randint(1,100))

import datetime
print(datetime.date.today())

import json
student = {
    "name" : "charan",
    "branch" : "CSE",
    "year" : 2
}
data = json.dumps(student)
print(data)
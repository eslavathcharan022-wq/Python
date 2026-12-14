import re

num = input("Enter mobile number: ")

if re.match(r'^[6-9]\d{9}$', num):
    print("Valid Number")
else:
    print("Invalid Number")
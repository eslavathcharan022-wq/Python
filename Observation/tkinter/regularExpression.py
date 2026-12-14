import re

# Take input from user
email = input("Enter your email: ")

# Define regex pattern
pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

# Validate email
if re.match(pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")
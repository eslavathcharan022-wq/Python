# Creating user-defined exception
class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise InvalidAgeError("Age must be 18 or above")

    else:
        print("You are eligible to vote")

except InvalidAgeError as e:
    print("Exception:", e)

except ValueError:
    print("Invalid input! Please enter a number.")
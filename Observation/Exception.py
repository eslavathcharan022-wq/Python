try:
    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))

    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed")

except ValueError:
    print("Error: Please enter valid numbers")

finally:
    print("Program Executed")
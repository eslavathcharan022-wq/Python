age = int(input("Enter age: "))

if age < 18:
    raise Exception("Not Eligible")
else:
    print("Eligible")
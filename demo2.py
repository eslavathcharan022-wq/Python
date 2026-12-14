def print_item(ID, **details):
    print(f"ID: {ID}")
    for key, value in details.items():
        print(f"{key} is {value}")


# Examples of calling the function with a 
# fixed argument and various numbers of keyword arguments
print_item(101, name="ABC", price=100)
print()
print_item(102, name="XYZ", color="black",price=1000)
a = 10.48
b = 20.67

print(a)
print(b)

# using type()

print(type(a))
print(type(b))

# type conversion 

print(float(45)) # converting the int to float.
print(float(True)) # converting the boolean to float.
# print(float('charan')) ValueError: could not convert string to float: 'charan'
print(float('22')) # converting the string number into float.
#print(float(10 + 5j))  IndentationError: unexpected indent.

print("\nArithmetic Operations:")
print("a + b =", a+b)
print("a - b =", a-b)
print("a * b =", a*b)
print("a //  b=",a//b)
print("a % b =", a%b)
print("a ** 2 =", a**2)
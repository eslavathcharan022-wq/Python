a = 10
b = 20

print(a)
print(b)

# using type()

print(type(a))
print(type(b))

print(oct(a)) # converting the int to oct value.
print(bin(a)) # converting the int to binary value.
print(hex(a)) # converting the int to hexa decimal value.

# type conversion 

print(int(45.435)) # converting the float to int.
print(int(True)) # converting the boolean to int.
# print(int('charan'))  invalid literal for int() error
print(int('22')) # converting the string number into int.
# print(int(10 + 5j)) Type error: can't convert complex to int.

print("\nArithmetic Operations:")
print("a + b =", a+b)
print("a - b =", a-b)
print("a * b =", a*b)
print("a //  b=",a//b )
print("a % b =", a%b)
print("a ** 2 =", a**2 )
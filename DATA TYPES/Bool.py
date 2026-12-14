a = True
b = False

print("Value of a:", a)
print("Value of b:", b)

# checking type
print("Datatype of a:", type(a))
print("Datatype of b:", type(b))

# Type conversion.
print("\nType conversion or casting.")
print(bool(0))  #False
print(bool(1))  #True
print(bool(10))  #True
print(bool(10.5))  #True
print(bool(0.175))  #True
print(bool(0.0))    #False
print(bool(10-3j))  #True
print(bool(0+1.5j)) #True
print(bool(0+0j))   #False
print(bool("True"))  #True
print(bool("False")) #True
print(bool(""))     #False

print("\nArithmetic Operations:")
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / True =", a / True)
print("a // True =", a // True)
print("a % True =", a % True)
print("a ** b =", a ** b)
print("b ** a =", b ** a)

# Note: a / b, a // b, a % b will cause ZeroDivisionError

# declaring complex numbers
c1 = 3 + 4j
c2 = 1 - 2j
c3 = complex(5, 6)   # using complex() function

print("Value of c1:", c1)
print("Value of c2:", c2)
print("Value of c3:", c3)

# checking type
print("Datatype of c1:", type(c1))

# accessing real and imaginary parts
print("\nReal part of c1:", c1.real)
print("Imaginary part of c1:", c1.imag)

# conjugate
print("\nConjugate of c1:", c1.conjugate())

# type conversion
print("\n Type convertion or type casting.")
print(complex(12)) # converting int to complex.
print(complex(45.356)) # converting float to complex.
print(complex(True)) # converting boolean to complex.
print(complex('15')) # converting string number value to complex.
#print(complex('charan')) ValueError: complex() arg is a malformed string

# arithmetic operation.

print("\n Arithmetic operations.")
print("c1 + c2 =", c1 + c2)
print("c1 - c2 =", c1 - c2)
print("c1 * c2 =", c1 * c2)
print("c1 / c2 =", c1 / c2)    # modulus(%) and floor division(//) is not allowed in python.
print("c1 ** 2 =", c1 ** 2)



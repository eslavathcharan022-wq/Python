# Program on tuple datatype in Python

# declaring tuples
t1 = (10, 20, 30, 40, 50)
t2 = ("apple", "banana", "cherry")
t3 = (1, 2.5, "hello", True)

print("Tuple 1:", t1)
print("Tuple 2:", t2)
print("Tuple 3 (mixed types):", t3)

# checking type
print("\nDatatype of t1:", type(t1))

# indexing and slicing
print("\nIndexing and Slicing:")
print("First element of t1:", t1[0])
print("Last element of t1:", t1[-1])
print("Slicing t1[1:4]:", t1[1:4])
print("Slicing t1[:]:",t1[:])
print("Slicing t1[:4]:",t1[:4])
print("Slicing t1[1:]:",t1[1:])

# concatenation and repetition
print("\nTuple Operations:")
print("Concatenation:", t1 + (60, 70))
print("Repetition:", t2 * 2)

# length of tuple
print("Length of t1:", len(t1))

# membership
print("\nMembership:")
print("20 in t1:", 20 in t1)
print("'mango' not in t2:", "mango" not in t2)

# tuple unpacking
a, b, c = (100, 200, 300)
print("\nTuple Unpacking:")
print("a =", a)
print("b =", b)
print("c =", c)

# built-in functions
nums = (5, 2, 9, 1, 7)
print("\nBuilt-in Functions on nums tuple:")
print("Max:", max(nums))
print("Min:", min(nums))
print("Sum:", sum(nums))
print("Sorted (returns list):", sorted(nums))

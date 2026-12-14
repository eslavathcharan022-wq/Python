# Program on set datatype in Python

# declaring sets
s1 = {10, 20, 30, 40, 50}
s2 = {"apple", "banana", "cherry"}
s3 = {10, 20, 10, 30, 20}   # duplicates will be removed

print("Set 1:", s1)
print("Set 2:", s2)
print("Set 3 (duplicates removed):", s3)

# checking type
print("\nDatatype of s1:", type(s1))

# adding elements
s1.add(60)
s2.add("mango")
print("\nAfter adding elements:")
print("s1:", s1)
print("s2:", s2)

# removing elements
s1.remove(20)     # remove specific element (error if not present)
s2.discard("apple")  # discard (no error if not present)
print("\nAfter removing elements:")
print("s1:", s1)
print("s2:", s2)

# set operations
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

print("\nSet Operations:")
print("Union:", a | b)            # or a.union(b)
print("Intersection:", a & b)     # or a.intersection(b)
print("Difference (a-b):", a - b) # or a.difference(b)
print("Symmetric Difference:", a ^ b)  # or a.symmetric_difference(b)

# membership
print("\nMembership:")
print("3 in a:", 3 in a)
print("9 not in b:", 9 not in b)

# built-in functions
nums = {5, 2, 9, 1, 7}
print("\nBuilt-in Functions on nums set:")
print("Max:", max(nums))
print("Min:", min(nums))
print("Sum:", sum(nums))
print("Sorted (returns list):", sorted(nums))

# Program on list datatype in Python

# declaring lists
list1 = [10, 20, 30, 40, 50]
list2 = ["apple", "banana", "cherry"]
list3 = [1, 2.5, "hello", True]

print("List 1:", list1)
print("List 2:", list2)
print("List 3 (mixed types):", list3)

# checking type
print("\nDatatype of list1:", type(list1))

# indexing and slicing
print("\nIndexing and Slicing:")
print("First element of list1:", list1[0])
print("Last element of list1:", list1[-1])
print("Slicing list1[1:4]:", list1[1:4])
print("Slicing list1[:]:",list1[:])
print("Slicing list1[:4]:",list1[:4])
print("Slicing list1[1:]:",list1[1:])

# modifying list
list1[2] = 99
print("\nModified list1:", list1)

# adding elements
list1.append(60)     # add at end
list1.insert(2, 15)  # insert at index 2
print("After append & insert:", list1)

# removing elements
list1.remove(20)     # remove by value
popped = list1.pop() # remove last element
print("After remove & pop:", list1)
print("Popped element:", popped)

# list operations
list4 = [1, 2, 3]
list5 = [4, 5]

print("\nList Operations:")
print("Concatenation:", list4 + list5)
print("Repetition:", list4 * 2)
print("Length of list4:", len(list4))

# membership
print("\nMembership:")
print("2 in list4:", 2 in list4)
print("10 not in list4:", 10 not in list4)

# built-in functions
print("\nBuilt-in Functions:")
nums = [5, 2, 9, 1, 7]
print("Original nums:", nums)
print("Max:", max(nums))
print("Min:", min(nums))
print("Sum:", sum(nums))
nums.sort()
print("Sorted:", nums)
nums.reverse()
print("Reversed:", nums)

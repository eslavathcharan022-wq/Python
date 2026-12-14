# Program on dictionary datatype in Python

# declaring dictionaries
student = {
    "name": "Charan",
    "age": 21,
    "branch": "CSE",
    "marks": 85
}

print("Dictionary:", student)

# accessing values
print("\nAccessing Values:")
print("Name:", student["name"])
print("Age:", student.get("age"))  # safer way

# updating values
student["marks"] = 90
print("\nAfter updating marks:", student)

# adding new key-value pair
student["college"] = "JNTU"
print("After adding college:", student)

# removing elements
student.pop("branch")    # remove by key
print("\nAfter removing branch:", student)

del student["age"]       # delete specific key
print("After deleting age:", student)

# dictionary operations
person1 = {"a": 1, "b": 2, "c": 3}
person2 = {"c": 30, "d": 40}

# merging two dicts
merged = {**person1, **person2}   # person2 overwrites person1 values
print("\nMerged Dictionary:", merged)

# dictionary methods
print("\nDictionary Methods:")
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

# loop through dictionary
print("\nLooping through dictionary:")
for key, value in student.items():
    print(key, ":", value)

# Program on string datatype in Python

s1 = "Hello"
s2 = 'Python'

print("String 1:", s1)
print("String 2:", s2)

# checking type
print("\nDatatype of s1:", type(s1))

# string concatenation
concat = s1 + " " + s2
print("\nConcatenation:", concat)

# string repetition
repeat = s1 * 3
print("Repetition:", repeat)

# indexing and slicing
print("\nIndexing and Slicing:")
print("First character of s1:", s1[0])
print("Last character of s1:", s1[-1])
print("Substring of s2 (0 to 3):", s2[0:4])
print("string with giving starting index:",s1[1:])
print("string with giving ending index:",s1[:4])
#print(s1[20])         IndexError: string index out of range

# length of string
print("\nLength of s1:", len(s1))

# membership
print("\nMembership:")
print("'H' in s1:", 'H' in s1)
print("'z' not in s2:", 'z' not in s2)

# built-in string methods
print("\nString Methods:")
print("Uppercase:", s2.upper())
print("Lowercase:", s2.lower())
print("Title case:", "hello world".title())
print("Replace:", s1.replace("Hello", "Hi"))
print("Split:", s2.split("t"))
print("Join:", "-".join(["P", "Y", "T", "H", "O", "N"]))

# Type Casting

print("\nType Casting.")
print(str(16),type(str(16))) # converting int to str.
print(str(19.54),type(str(19.54))) # converting float to str.
print(str(True),type(str(True))) # converting bool to str.
print(str(10+5j),type(str(10+5j))) # converting complex to str.

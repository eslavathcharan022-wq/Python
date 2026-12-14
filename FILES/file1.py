f = open("demo.txt","r")

line1= f.readline()
print(line1)

line2= f.readline()
print(line2)

# data = f.read()
# print(data)         if we read the complete files once we cannot read again because the pointer is moving.

f.close()
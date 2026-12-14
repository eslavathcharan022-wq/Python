f = open("demo.txt","r+")  # r+ mode is used to override the date from start of the file as how many letters we write.

f.write("c")
data = f.read()
print(data)

f.close()
file = open("sample.txt","w")
file.write("Hello charan\nWelcome to python programming.")
file.close()

file = open("sample.txt","r")
content = file.read()
print(content)
file.close()
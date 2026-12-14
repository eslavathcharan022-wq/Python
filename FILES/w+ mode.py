f = open("demo.txt","w+")  # it will override the complete data.

print(f.read())
f.write("raj")
f.write("charan");
#print(f.read())

f.close()
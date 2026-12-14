with open("demo.txt","r") as f:
    data = f.read()
    print(data)
    f.close()

with open ("demo.txt","w") as f:
    f.write("charan")
    f.close()
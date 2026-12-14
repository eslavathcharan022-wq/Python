with open("demo.txt","r") as f:
    data = f.read()
    print(data)

new_data = data.replace("charan","karthik")
print(new_data)    
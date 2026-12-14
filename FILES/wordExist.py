with open("demo.txt","r") as f:
    data = f.read()
    word = "good"
    if data.find(word) != -1:
        print("Found")
    else:
        print("Not found")    
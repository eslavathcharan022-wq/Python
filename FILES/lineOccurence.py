def check_line():
    word = "nalgonda."
    data = True
    line_no = 1
    with open("demo.txt","r") as f:
        while data:
            data = f.readline()
            if word in data:
                print(line_no)
                return
            line_no += 1   

    return -1

check_line()    

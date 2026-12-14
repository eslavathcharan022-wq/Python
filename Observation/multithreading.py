import threading

def print_numbers():
    for i in range(1, 6):
        print("Thread1: Number =", i)

def print_squares():
    for i in range(1, 6):
        print("Thread2: square of ",i,"=", i*i)

t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_squares)

t1.start()
t2.start()

t1.join()
t2.join()

print("Execution Completed")
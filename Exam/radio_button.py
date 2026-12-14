from tkinter import *

root = Tk()
root.title("Radio Button Example")
root.geometry("300x200")
var = IntVar()

Radiobutton(root, text="Male", variable=var, value=1).pack()
Radiobutton(root, text="Female", variable=var, value=2).pack()

root.mainloop()
import tkinter as tk
from tkinter import messagebox

def show_selection():
    selected = []

    if var1.get() == 1:
        selected.append("Cricket")
    if var2.get() == 1:
        selected.append("Football")
    if var3.get() == 1:
        selected.append("Chess")

    if selected:
        messagebox.showinfo("Selected", "You selected: " + ", ".join(selected))
    else:
        messagebox.showwarning("No Selection", "Nothing selected")

root = tk.Tk()
root.title("Checkbutton Example")
root.geometry("300x250")

var1 = tk.IntVar()
var2 = tk.IntVar()
var3 = tk.IntVar()

tk.Label(root, text="Select your hobbies").pack(pady=10)

tk.Checkbutton(root, text="Cricket", variable=var1).pack()
tk.Checkbutton(root, text="Football", variable=var2).pack()
tk.Checkbutton(root, text="Chess", variable=var3).pack()

tk.Button(root, text="Submit", command=show_selection).pack(pady=20)

root.mainloop()
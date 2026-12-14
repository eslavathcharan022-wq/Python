import tkinter as tk

root = tk.Tk()
root.title("Simple GUI")
root.geometry("300x200")

def show():
    label.config(text="hello world")

label = tk.Label(root, text="welcome")
label.pack()

button = tk.Button(root, text="Click", command=show)
button.pack()

root.mainloop()
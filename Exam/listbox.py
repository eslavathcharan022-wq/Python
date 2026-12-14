import tkinter as tk

def show():
    selected = lb.get(lb.curselection())
    print("Selected:", selected)

root = tk.Tk()
root.title("Listbox Example")

# Create Listbox
lb = tk.Listbox(root)

# Insert items
lb.insert(1, "Apple")
lb.insert(2, "Banana")
lb.insert(3, "Mango")
lb.insert(4, "Orange")

lb.pack()

# Button
btn = tk.Button(root, text="Show", command=show)
btn.pack()

root.mainloop()
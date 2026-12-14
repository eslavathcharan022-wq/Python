import tkinter as tk

def show(event):
    print("Mouse Click at:", event.x, event.y)

root = tk.Tk()

root.bind("<Button-1>", show)

root.mainloop()
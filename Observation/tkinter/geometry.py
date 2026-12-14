import tkinter as tk

root = tk.Tk()
root.title("Combined Geometry Managers")
root.geometry("400x300")

# -------- PACK --------
top_frame = tk.Frame(root, bg="lightblue")
top_frame.pack(fill="x")

title = tk.Label(top_frame, text="User Form", bg="lightblue", font=("Arial", 14))
title.pack(pady=10)

# -------- GRID --------
middle_frame = tk.Frame(root)
middle_frame.pack(pady=20)

tk.Label(middle_frame, text="Name").grid(row=0, column=0, padx=5, pady=5)
tk.Entry(middle_frame).grid(row=0, column=1, padx=5, pady=5)

tk.Label(middle_frame, text="Age").grid(row=1, column=0, padx=5, pady=5)
tk.Entry(middle_frame).grid(row=1, column=1, padx=5, pady=5)

# -------- PLACE --------
def submit():
    print("Submitted!")

submit_btn = tk.Button(root, text="Submit", command=submit)
submit_btn.place(x=150, y=230)

root.mainloop()
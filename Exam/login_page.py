import tkinter as tk
from tkinter import messagebox

correct_username = "admin"
correct_password = "1234"

def login():
    username = entry_user.get()
    password = entry_pass.get()

    if username == correct_username and password == correct_password:
        messagebox.showinfo("Login Success", "Welcome " + username)
    else:
        messagebox.showerror("Login Failed", "Invalid Username or Password")


root = tk.Tk()
root.title("Login Page")
root.geometry("300x200")

tk.Label(root, text="Username").pack(pady=5)
entry_user = tk.Entry(root)
entry_user.pack(pady=5)

tk.Label(root, text="Password").pack(pady=5)
entry_pass = tk.Entry(root, show="*")
entry_pass.pack(pady=5)

tk.Button(root, text="Login", command=login).pack(pady=10)

root.mainloop()
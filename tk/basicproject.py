import tkinter as tk
from tkinter import messagebox
import mysql.connector


class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student App")
        self.root.geometry("450x450")

        # Connect to MySQL Database
        self.conn = mysql.connector.connect(
            host="localhost",      # your MySQL host
            user="root",           # your MySQL username
            password="1234",   # your MySQL password
            database="student_details"  # database name
        )
        self.cursor = self.conn.cursor()

        # Create table if not exists
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE,
                password VARCHAR(50),
                course VARCHAR(20),
                pin VARCHAR(10)
            )
        """)

        self.current_user = None
        self.welcome_screen()

    def clear_screen(self):
        """Clear all widgets from the screen."""
        for widget in self.root.winfo_children():
            widget.destroy()

    def welcome_screen(self):
        """Initial welcome screen."""
        self.clear_screen()

        tk.Label(self.root, text="Welcome to Student App",
                 font=("Arial", 18, "bold")).pack(pady=20)

        tk.Button(self.root, text="Login", width=20,
                  command=self.login_screen).pack(pady=10)

        tk.Button(self.root, text="Register", width=20,
                  command=self.register_screen).pack(pady=10)

    def register_screen(self):
        """Screen for student registration."""
        self.clear_screen()

        tk.Label(self.root, text="Register", font=("Arial", 16, "bold")).pack(pady=10)

        # Username
        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        # Password
        tk.Label(self.root, text="Password:").pack()
        password_entry = tk.Entry(self.root, show="*")
        password_entry.pack()

        # Confirm Password
        tk.Label(self.root, text="Re-enter Password:").pack()
        confirm_entry = tk.Entry(self.root, show="*")
        confirm_entry.pack()

        # Course (OptionMenu)
        tk.Label(self.root, text="Course:").pack()
        course_var = tk.StringVar(self.root)
        course_var.set("Select Course")
        courses = ["CSE", "ECE", "EEE", "MECH", "CIVIL", "IT"]
        tk.OptionMenu(self.root, course_var, *courses).pack()

        # PIN
        tk.Label(self.root, text="PIN:").pack()
        pin_entry = tk.Entry(self.root, show="*")
        pin_entry.pack()

        def register():
            username = username_entry.get()
            password = password_entry.get()
            confirm_password = confirm_entry.get()
            course = course_var.get()
            pin = pin_entry.get()

            # Validation
            if not (username and password and confirm_password and pin):
                messagebox.showerror("Error", "All fields are required!")
                return
            if password != confirm_password:
                messagebox.showerror("Error", "Passwords do not match!")
                return
            if course == "Select Course":
                messagebox.showerror("Error", "Please select a course!")
                return

            # Insert into database
            try:
                self.cursor.execute(
                    "INSERT INTO students (username, password, course, pin) VALUES (%s, %s, %s, %s)",
                    (username, password, course, pin)
                )
                self.conn.commit()
                self.current_user = username
                self.success_screen("Registered Successfully!", show_details=True)
            except mysql.connector.IntegrityError:
                messagebox.showerror("Error", "User already exists!")

        tk.Button(self.root, text="Submit", command=register).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.welcome_screen).pack()

    def login_screen(self):
        """Screen for student login."""
        self.clear_screen()

        tk.Label(self.root, text="Login", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        tk.Label(self.root, text="Password:").pack()
        password_entry = tk.Entry(self.root, show="*")
        password_entry.pack()

        def login():
            username = username_entry.get()
            password = password_entry.get()

            self.cursor.execute(
                "SELECT * FROM students WHERE username=%s AND password=%s",
                (username, password)
            )
            result = self.cursor.fetchone()

            if result:
                self.current_user = username
                self.success_screen("Login Successful!", show_details=True)
            else:
                messagebox.showerror("Error", "Invalid credentials!")

        tk.Button(self.root, text="Login", command=login).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.welcome_screen).pack()

    def success_screen(self, message, show_details=False):
        """Success message screen with student details."""
        self.clear_screen()

        tk.Label(self.root, text=message, font=("Arial", 16, "bold"),
                 fg="green").pack(pady=15)

        if show_details and self.current_user:
            self.cursor.execute(
                "SELECT username, course, pin FROM students WHERE username=%s",
                (self.current_user,)
            )
            student = self.cursor.fetchone()

            if student:
                tk.Label(self.root, text=f"Username: {student[0]}",
                         font=("Arial", 12)).pack(pady=3)
                tk.Label(self.root, text=f"Course: {student[1]}",
                         font=("Arial", 12)).pack(pady=3)
                tk.Label(self.root, text=f"PIN: {student[2]}",
                         font=("Arial", 12)).pack(pady=3)

        tk.Button(self.root, text="Go to Welcome", command=self.welcome_screen).pack(pady=15)


# Run the App
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()

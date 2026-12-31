import sqlite3 
import tkinter as tk
from tkinter import messagebox

conn = sqlite3.connect("teacher.db")
cursor = conn.cursor()
cursor.execute(
    """
create table if not exists users(
user_id integer primary key autoincrement,
name text,
age integer,
password text
)"""
)
print("successfully created database and user table")
root=tk.Tk()
root.geometry("500x400")
root.title("Registration")

registration_frame = tk.Frame(root)

name_var = tk.StringVar()
age_var = tk.StringVar()
password_var = tk.StringVar()

def register():
    name = name_var.get()
    age = age_var.get()
    password = password_var.get()

    if name == "" or age == "" or password == "":
        messagebox.showerror("Error", "Please fill in all fields")
        return
    if not age.isdigit():
        messagebox.showerror("Error", "Age is not a number")
        return

    age = int(age)
    cursor.execute(
    """INSERT INTO users (name, age, password) VALUES (?, ?, ?)""",
    [name, age, password]
    )
    conn.commit()
    messagebox.showinfo("Successful", "Registration successful")


nameLable = tk.Label(registration_frame, text="Name:").pack()
nameEntry = tk.Entry(registration_frame, textvariable=name_var).pack()

ageLable = tk.Label(registration_frame, text="Age:").pack()
ageEntry = tk.Entry(registration_frame, textvariable=age_var).pack()

passwordLable = tk.Label(registration_frame, text="Password:").pack()
passwordEntry = tk.Entry(registration_frame, textvariable=password_var).pack()

submitbutton = tk.Button(registration_frame, text="Button", command=register).pack()
registration_frame.pack()

conn.commit()
root.mainloop()
conn.close()
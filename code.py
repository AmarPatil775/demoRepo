import tkinter as tk
import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="student_db"
)
cursor = db.cursor()

def add_student():
    r = roll.get()
    n = name.get()
    c = clas.get()
    m = marks.get()

    cursor.execute(
        "INSERT INTO students VALUES (%s,%s,%s,%s)",
        (r,n,c,m)
    )
    db.commit()
    status.config(text="Student Added Successfully")

root = tk.Tk()
root.title("Student Management System")
root.geometry("400x350")

tk.Label(root,text="Roll No").pack()
roll = tk.Entry(root)
roll.pack()

tk.Label(root,text="Name").pack()
name = tk.Entry(root)
name.pack()

tk.Label(root,text="Class").pack()
clas = tk.Entry(root)
clas.pack()

tk.Label(root,text="Marks").pack()
marks = tk.Entry(root)
marks.pack()

tk.Button(root,text="Add Student",command=add_student).pack()
status = tk.Label(root,text="")
status.pack()

root.mainloop()

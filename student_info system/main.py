import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import database as db

db.connect()

root = tk.Tk()
root.title("Student Info & Attendance System")
root.geometry("1100x700")
root.configure(bg="#f0f4f7")

style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Segoe UI", 11), padding=6)
style.configure("TLabel", font=("Segoe UI", 11))
style.configure("TEntry", font=("Segoe UI", 11))
style.configure("TNotebook", background="#e9f1f7")
style.configure("TNotebook.Tab", font=('Segoe UI', 12, 'bold'), padding=10)

notebook = ttk.Notebook(root)
frame_students = ttk.Frame(notebook)
frame_attendance = ttk.Frame(notebook)

notebook.add(frame_students, text="🎓 Students")
notebook.add(frame_attendance, text="🗓 Attendance")
notebook.pack(fill='both', expand=True, padx=10, pady=10)

# ====== Form Fields ======
fields = [
    ("Name", "name"), ("Year", "year"), ("Department", "department"),
    ("Reg No", "reg_no"), ("Blood Group", "blood_group"), ("DOB", "dob"),
    ("Caste", "caste"), ("Religion", "religion"), ("Address", "address"),
    ("Email", "email"), ("Phone", "phone"), ("Roll No", "roll_no"),
    ("Father Name", "father_name"), ("Mother Name", "mother_name")
]
form_vars = {key: tk.StringVar() for _, key in fields}

def add_student():
    values = [form_vars[key].get() for _, key in fields]
    if all(values):
        try:
            db.insert_student(values)
            messagebox.showinfo("Success", "Student added successfully.")
            for var in form_vars.values():
                var.set("")
            show_students()
        except Exception as e:
            messagebox.showerror("Error", str(e))
    else:
        messagebox.showwarning("Missing Data", "All fields are required.")

# ====== Layout Form ======
form_frame = ttk.LabelFrame(frame_students, text="Student Information")
form_frame.pack(padx=10, pady=10, fill="x")

for index, (label, key) in enumerate(fields):
    ttk.Label(form_frame, text=label + ":").grid(row=index // 3, column=(index % 3) * 2, padx=5, pady=5, sticky='e')
    ttk.Entry(form_frame, textvariable=form_vars[key], width=25).grid(row=index // 3, column=(index % 3) * 2 + 1, padx=5, pady=5)

ttk.Button(form_frame, text="Add Student", command=add_student).grid(row=5, column=5, padx=10, pady=10)

# ====== Student Table ======
columns = ["ID"] + [key for _, key in fields]
student_table = ttk.Treeview(frame_students, columns=columns, show="headings", height=12)
for col in columns:
    student_table.heading(col, text=col.replace("_", " ").title())
    student_table.column(col, width=120 if col != "ID" else 50)

student_table.pack(padx=10, pady=10, fill="both", expand=True)

def show_students():
    student_table.delete(*student_table.get_children())
    for row in db.view_students():
        student_table.insert("", "end", values=row)

def delete_student():
    selected = student_table.selection()
    if selected:
        roll = student_table.item(selected[0])['values'][12]  # roll_no column
        db.delete_student(roll)
        show_students()
        messagebox.showinfo("Deleted", f"Student with Roll No {roll} deleted.")
    else:
        messagebox.showwarning("No Selection", "Select a student to delete.")

ttk.Button(frame_students, text="Refresh", command=show_students).pack(pady=5)
ttk.Button(frame_students, text="Delete Selected", command=delete_student).pack(pady=5)

show_students()

# ====== Attendance Tab ======
att_roll_var = tk.StringVar()
att_status_var = tk.StringVar(value="Present")

att_form = ttk.LabelFrame(frame_attendance, text="Mark Attendance")
att_form.pack(padx=10, pady=10, fill="x")

ttk.Label(att_form, text="Roll No:").grid(row=0, column=0, padx=5, pady=5)
ttk.Entry(att_form, textvariable=att_roll_var).grid(row=0, column=1, padx=5)

ttk.Label(att_form, text="Status:").grid(row=0, column=2, padx=5)
ttk.Combobox(att_form, textvariable=att_status_var, values=["Present", "Absent"]).grid(row=0, column=3, padx=5)

def mark_attendance():
    roll = att_roll_var.get()
    status = att_status_var.get()
    date = datetime.now().strftime("%Y-%m-%d")
    if roll and status:
        try:
            db.mark_attendance(roll, date, status)
            messagebox.showinfo("Marked", f"{status} marked for Roll No: {roll}")
            show_attendance()
            att_roll_var.set("")
        except Exception as e:
            messagebox.showerror("Error", str(e))
    else:
        messagebox.showwarning("Missing", "Please enter roll number and status")

ttk.Button(att_form, text="Mark Attendance", command=mark_attendance).grid(row=0, column=4, padx=10)

# ====== Attendance Table ======
att_table = ttk.Treeview(frame_attendance, columns=("ID", "Roll No", "Date", "Status"), show="headings", height=15)
for col in ("ID", "Roll No", "Date", "Status"):
    att_table.heading(col, text=col)
    att_table.column(col, width=150 if col != "ID" else 60)

att_table.pack(padx=10, pady=10)

def show_attendance():
    att_table.delete(*att_table.get_children())
    for row in db.view_attendance():
        att_table.insert("", "end", values=row)

ttk.Button(frame_attendance, text="Refresh Attendance", command=show_attendance).pack(pady=5)

show_attendance()
root.mainloop()

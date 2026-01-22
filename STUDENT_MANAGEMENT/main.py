from tkinter import *
import database

# Initialize DB
database.connect()

def get_selected_row(event):
    global selected_tuple
    index = listbox.curselection()
    if index:
        selected_tuple = listbox.get(index)
        entry_name.delete(0, END)
        entry_name.insert(END, selected_tuple[1])
        entry_age.delete(0, END)
        entry_age.insert(END, selected_tuple[2])
        entry_gender.delete(0, END)
        entry_gender.insert(END, selected_tuple[3])
        entry_course.delete(0, END)
        entry_course.insert(END, selected_tuple[4])

def view_command():
    listbox.delete(0, END)
    for row in database.view():
        listbox.insert(END, row)

def search_command():
    listbox.delete(0, END)
    for row in database.search(name_text.get(), age_text.get(), gender_text.get(), course_text.get()):
        listbox.insert(END, row)

def add_command():
    database.insert(name_text.get(), age_text.get(), gender_text.get(), course_text.get())
    view_command()

def delete_command():
    database.delete(selected_tuple[0])
    view_command()

def update_command():
    database.update(selected_tuple[0], name_text.get(), age_text.get(), gender_text.get(), course_text.get())
    view_command()

def clear_fields():
    entry_name.delete(0, END)
    entry_age.delete(0, END)
    entry_gender.delete(0, END)
    entry_course.delete(0, END)

# GUI setup
window = Tk()
window.title("Student Information Management System")

# Labels
Label(window, text="Name").grid(row=0, column=0)
Label(window, text="Age").grid(row=0, column=2)
Label(window, text="Gender").grid(row=1, column=0)
Label(window, text="Course").grid(row=1, column=2)

# Entries
name_text = StringVar()
entry_name = Entry(window, textvariable=name_text)
entry_name.grid(row=0, column=1)

age_text = StringVar()
entry_age = Entry(window, textvariable=age_text)
entry_age.grid(row=0, column=3)

gender_text = StringVar()
entry_gender = Entry(window, textvariable=gender_text)
entry_gender.grid(row=1, column=1)

course_text = StringVar()
entry_course = Entry(window, textvariable=course_text)
entry_course.grid(row=1, column=3)

# Listbox
listbox = Listbox(window, height=10, width=50)
listbox.grid(row=2, column=0, rowspan=6, columnspan=2)

# Scrollbar
scrollbar = Scrollbar(window)
scrollbar.grid(row=2, column=2, rowspan=6, sticky='ns')

listbox.configure(yscrollcommand=scrollbar.set)
scrollbar.configure(command=listbox.yview)

listbox.bind('<<ListboxSelect>>', get_selected_row)

# Buttons
Button(window, text="View All", width=12, command=view_command).grid(row=2, column=3)
Button(window, text="Search", width=12, command=search_command).grid(row=3, column=3)
Button(window, text="Add", width=12, command=add_command).grid(row=4, column=3)
Button(window, text="Update", width=12, command=update_command).grid(row=5, column=3)
Button(window, text="Delete", width=12, command=delete_command).grid(row=6, column=3)
Button(window, text="Clear", width=12, command=clear_fields).grid(row=7, column=3)
Button(window, text="Close", width=12, command=window.quit).grid(row=8, column=3)

window.mainloop()

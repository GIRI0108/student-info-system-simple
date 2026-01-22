import sqlite3

def connect():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            year TEXT,
            department TEXT,
            reg_no TEXT UNIQUE,
            blood_group TEXT,
            dob TEXT,
            caste TEXT,
            religion TEXT,
            address TEXT,
            email TEXT,
            phone TEXT,
            roll_no TEXT UNIQUE,
            father_name TEXT,
            mother_name TEXT
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no TEXT,
            date TEXT,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()

def insert_student(data):
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO student (
            name, year, department, reg_no, blood_group, dob, caste, religion, address,
            email, phone, roll_no, father_name, mother_name
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)
    conn.commit()
    conn.close()

def view_students():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM student")
    rows = cur.fetchall()
    conn.close()
    return rows

def delete_student(roll_no):
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM student WHERE roll_no=?", (roll_no,))
    conn.commit()
    conn.close()

def mark_attendance(roll_no, date, status):
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO attendance (roll_no, date, status) VALUES (?, ?, ?)", (roll_no, date, status))
    conn.commit()
    conn.close()

def view_attendance():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM attendance")
    rows = cur.fetchall()
    conn.close()
    return rows

import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    course TEXT NOT NULL,
    marks REAL
)
""")
conn.commit()


def add_student():
    name = input("Enter name: ")
    course = input("Enter course: ")

    try:
        marks = float(input("Enter marks: "))
    except ValueError:
        print("Please enter valid marks!")
        return

    cursor.execute(
        "INSERT INTO students (name, course, marks) VALUES (?, ?, ?)",
        (name, course, marks)
    )
    conn.commit()
    print("Student added successfully!")


def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if not students:
        print("No students found!")
    else:
        for student in students:
            print(student)


def search_student():
    sid = input("Enter student ID: ")

    cursor.execute("SELECT * FROM students WHERE id = ?", (sid,))
    student = cursor.fetchone()

    if student:
        print(student)
    else:
        print("Student not found!")


def update_student():
    sid = input("Enter student ID: ")

    cursor.execute("SELECT * FROM students WHERE id = ?", (sid,))
    student = cursor.fetchone()

    if not student:
        print("Student not found!")
        return

    name = input("Enter new name: ")
    course = input("Enter new course: ")

    try:
        marks = float(input("Enter new marks: "))
    except ValueError:
        print("Invalid marks!")
        return

    cursor.execute("""
        UPDATE students
        SET name = ?, course = ?, marks = ?
        WHERE id = ?
    """, (name, course, marks, sid))

    conn.commit()
    print("Student updated successfully!")


def delete_student():
    sid = input("Enter student ID: ")

    cursor.execute("DELETE FROM students WHERE id = ?", (sid,))
    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        break
    else:
        print("Invalid choice!")

conn.close()
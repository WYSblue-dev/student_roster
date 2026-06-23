import sqlite3

connection = sqlite3.connect("school.db")

cursor = connection.cursor()
cursor.execute("PRAGMA foreign_key = ON")

cursor.execute("""
    CREATE IF NOT EXIST students (
        id PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        grade INTEGER NOT NULL,
        gpa REAL
        )
""")

# write function for each operation.
# add_student(name, grade, gpa)
# get_all_students()
# get_student_by_id(student_id)
# update_student_gpa(student_id, new_gpa)
# delete_student(student_id)

# demonstrtion requirements
# add at least 4 students
# print all students
# update one sutdent's gpa
# delete one student
# print all sutdents again to confirm changes
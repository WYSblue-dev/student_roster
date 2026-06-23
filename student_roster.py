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
def add_student(name, grade, gpa):
    """This is going to be the create of the CRUD operations. Its parameters
    expect to have 3 arguments passed to it. They should be typed as strs. If
    the data entered through the arguments doesn't meet the table constraints
    then we will ignore that entry. We use the placeholders to avoid the sql
    injection attacks."""
    cursor.execute("""
    INSERT OR IGNORE INTO students (name, grade, gpa)
    VALUES (?, ?, ?)
    """, (name, grade, gpa))
    # there should be a commit that resides inside of here for the purpose of
    # the changes taking place in the database. (makemigrations)
    connection.commit()

# get_all_students()
def get_all_students():
    """This will be a read of the CRUD operations. In particular all rows"""
    # here we need to select the rows from the table. In our particular case
    # that will be where we use the execute method to select them.
    # cursor seems to house the current select with fetchall().
    rows = cursor.execute("SELECT * FROM students")
    print("=" * 30, "STUDENT DATA", "=" * 30)
    for row in rows:
        # this will be a long list if there is a lot of data
        print(f"Name - {row[1]} Grade - {row[2]} GPA - {row[3]}")
    # since this is a read we don't need to commit any changes
    print("=" * 72)


# ONE BIG THING THAT NEEDS TO BE CONSIDERED HERE IS THAT I DON'T SEE ANY RETURN
# STATMENTS SO THAT NEEDS TO BE ADDRESSED. SO THE FUNCTIONS CLOSE OUT.


# get_student_by_id(student_id)
def get_student_by_id(student_id):
    """This will be a read of the CRUD operations. In particular a singular row
    where it is accessed by its id."""
    # should I create a multi variable assignment to be able to catch the
    # values? Or should I be returning a value to return the obj itself?
    # If I want to be able to insert a particular value with execute don't I
    # need to be able to pass it as an argument to the execute call?
    student = cursor.execute("SELECT student FROM students WHERE id = {student_id}")
    # I think this is a row still assigned to a dictionary like obj so we can
    # index. Even if a tuple we can still index it right?
    print(f"Name - {student[1]} Grade - {student[2]} GPA - {student[3]}")

# update_student_gpa(student_id, new_gpa)
def update_student_gpa(student_id, new_gpa):
    """This is going to be the update of the CRUD operations. Don't forget the
    WHERE constraint that is crucial so all rows don't get update by mistake"""
    cursor.execute("""
    UPDATE students SET gpa = new_gpa WHERE id = student_id
    """)
    connection.commit()

# delete_student(student_id)
def delete_student(student_id):
    """This is going to be the delete of the CRUD operations. Don't forget the
    WHERE constraint that is crucial so all rows don't get update by mistake"""
    cursor.execute("""
    UPDATE students SET gpa = new_gpa WHERE id = student_id
    """)
    connection.commit()

# demonstrtion requirements
# add at least 4 students(perform the create function)
# print all students(perform the read function)
# update one sutdent's gpa(perform the update function)
# delete one student(perform the delete function)
# print all sutdents again to confirm changes(reuse the read function to see
# the changes that shold have taken place.)
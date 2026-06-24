import sqlite3

connection = sqlite3.connect("school.db")

cursor = connection.cursor()
# what does PRAGMA stand for?
cursor.execute("PRAGMA foreign_key = ON")

# creates the initial table for our students. This seems it will be redundent.
# The way that we fix this is by maybe making this a function itself and seeing
# if the file exist or not. Going forward we should keep that in mind. Running
# a script that doesn't handle the duplicates or particular database will
# produce mass duplicates
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        grade INTEGER NOT NULL,
        gpa REAL CHECK(gpa >= 0 AND gpa <= 5)
        )
""")

# write function for each operation.
# add_student(name, grade, gpa)
def add_student(name: str, grade: str, gpa: float):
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
    return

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
    return


# ONE BIG THING THAT NEEDS TO BE CONSIDERED HERE IS THAT I DON'T SEE ANY RETURN
# STATMENTS SO THAT NEEDS TO BE ADDRESSED. SO THE FUNCTIONS CLOSE OUT.


# get_student_by_id(student_id)
def get_student_by_id(student_id: int):
    """This will be a read of the CRUD operations. In particular a singular row
    where it is accessed by its id."""
    # should I create a multi variable assignment to be able to catch the
    # values? Or should I be returning a value to return the obj itself?
    # If I want to be able to insert a particular value with execute don't I
    # need to be able to pass it as an argument to the execute call? So in our
    # case do we use a values and place holders or does this format work?
    cursor.execute("SELECT name, grade, gpa FROM students WHERE id = ?", (student_id,))
    # I think this is a row still assigned to a dictionary like obj so we can
    # index. Even if a tuple we can still index it right?
    student = cursor.fetchone()
    return print(f"Name - {student[0]} Grade - {student[1]} GPA - {student[2]}")

# update_student_gpa(student_id, new_gpa)
def update_student_gpa(student_id: int, new_gpa: float):
    """This is going to be the update of the CRUD operations. Don't forget the
    WHERE constraint that is crucial so all rows don't get update by mistake"""
    # is this not working because we didn't have a placeholder?
    # we shouldn't use f strings here right?
    cursor.execute("""
    UPDATE students SET gpa = ? WHERE id = ?
    """, (student_id, new_gpa))
    connection.commit()
    # test to see the change.
    student_update = get_student_by_id(3)
    return student_update # will print the student.

# delete_student(student_id)
def delete_student(student_id):
    """This is going to be the delete of the CRUD operations. Don't forget the
    WHERE constraint that is crucial so all rows don't get update by mistake"""
    cursor.execute("""
    DELETE FROM students WHERE id = ?
    """, (student_id,))
    connection.commit()
    return

# demonstrtion requirements
# add at least 4 students(perform the create function)
add_student("Will Jerrells iii", "A+", 4.0)
add_student("Mike Conely", "B+", 3.0)
add_student("Justin Bell", "C-", 1.75)
add_student("Brian Wolfe", "A+", 4.0)


# print all students(perform the read function)
students = get_all_students()

# update one sutdent's gpa(perform the update function)
update_student_gpa(3, 3.0)

updated_students = get_all_students()

# delete one student(perform the delete function)
delete_student(student_id=3)

final_updated_students = get_all_students()

# There should be no justin belle anymore.

# print all sutdents again to confirm changes(reuse the read function to see
# the changes that shold have taken place.)
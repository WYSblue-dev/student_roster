"""
Exercise: Student Roster CRUD
Module 3 | Lesson 2 | ~30 min

Objective:
  Build the four core CRUD operations (Create, Read, Update, Delete) as
  Python functions that wrap parameterized SQL statements.
"""

import sqlite3


# ── Setup helpers (provided — do not modify) ──────────────────────────────────

def create_connection() -> sqlite3.Connection:
    """Return a connection to an in-memory database with the students table."""
    conn = sqlite3.connect(":memory:")

    # This changes returned rows from normal tuples into sqlite3.Row objects.
    # Row objects allow us to access values by column name:
    # student["name"] instead of only student[1].
    conn.row_factory = sqlite3.Row

    conn.execute("""
        CREATE TABLE students (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,
            name  TEXT    NOT NULL,
            grade INTEGER NOT NULL,
            gpa   REAL    DEFAULT 0.0
        )
    """)

    conn.commit()
    return conn


def print_roster(conn: sqlite3.Connection) -> None:
    """Print all students in a formatted table."""
    rows = conn.execute(
        "SELECT * FROM students ORDER BY id"
    ).fetchall()

    if not rows:
        print("  (roster is empty)")
        return

    print(f"  {'ID':<4} {'Name':<20} {'Grade':<6} {'GPA'}")
    print("  " + "-" * 40)

    for row in rows:
        print(
            f"  {row['id']:<4} "
            f"{row['name']:<20} "
            f"{row['grade']:<6} "
            f"{row['gpa']:.2f}"
        )


# ── CRUD functions ────────────────────────────────────────────────────────────

def add_student(
    conn: sqlite3.Connection,
    name: str,
    grade: int,
    gpa: float
) -> int:
    """
    CREATE operation.

    Insert a new student and return the automatically assigned student id.

    The question marks are placeholders. The actual values are passed
    separately as a tuple so we do not need to build SQL with f-strings.
    This also helps protect the database from SQL injection.
    """
    cursor = conn.execute("""
        INSERT INTO students (name, grade, gpa)
        VALUES (?, ?, ?)
    """, (name, grade, gpa))

    # INSERT changes the database, so the transaction needs to be committed.
    conn.commit()

    # lastrowid contains the automatically generated primary-key value.
    # For example, the first inserted student will normally have id 1.
    return cursor.lastrowid


def get_all_students(conn: sqlite3.Connection) -> list:
    """
    READ operation.

    Return every student as a list of sqlite3.Row objects.

    This function returns the records instead of printing them. That allows
    the caller to decide how the data should be displayed or otherwise used.
    """
    rows = conn.execute("""
        SELECT *
        FROM students
        ORDER BY id ASC
    """).fetchall()

    # SELECT does not change the database, so no commit is needed.
    return rows


def get_student_by_id(
    conn: sqlite3.Connection,
    student_id: int
):
    """
    READ operation.

    Return one student matching the supplied id.

    fetchone() returns:
      - one sqlite3.Row object when a match exists
      - None when no matching student exists
    """
    student = conn.execute("""
        SELECT *
        FROM students
        WHERE id = ?
    """, (student_id,)).fetchone()

    # The comma in (student_id,) is necessary because SQL parameters must
    # be passed as a sequence. Without the comma, it is just an integer
    # inside parentheses rather than a one-item tuple.
    return student


def update_student_gpa(
    conn: sqlite3.Connection,
    student_id: int,
    new_gpa: float
) -> bool:
    """
    UPDATE operation.

    Update the GPA belonging to one particular student.

    Return True when a row was updated and False when the student id
    did not exist.
    """
    cursor = conn.execute("""
        UPDATE students
        SET gpa = ?
        WHERE id = ?
    """, (new_gpa, student_id))

    # The placeholder order must match the SQL statement:
    #   first ?  -> new_gpa
    #   second ? -> student_id
    #
    # The WHERE clause is crucial. Without it, every student's GPA would
    # be updated.
    conn.commit()

    # rowcount tells us how many rows were affected by the UPDATE.
    return cursor.rowcount > 0


def delete_student(
    conn: sqlite3.Connection,
    student_id: int
) -> bool:
    """
    DELETE operation.

    Delete the student matching the supplied id.

    Return True when a row was deleted and False when no matching student
    existed.
    """
    cursor = conn.execute("""
        DELETE FROM students
        WHERE id = ?
    """, (student_id,))

    # DELETE changes the database, so it must be committed.
    # The WHERE clause prevents every student from being deleted.
    conn.commit()

    return cursor.rowcount > 0


# ── Test block ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    conn = create_connection()

    # CREATE
    print("Adding students...")
    id1 = add_student(conn, "Alice Johnson", 11, 3.8)
    id2 = add_student(conn, "Bob Williams", 10, 3.2)
    id3 = add_student(conn, "Carol Davis", 12, 3.9)
    print_roster(conn)

    # READ all students
    all_students = get_all_students(conn)
    print(f"\nThere are currently {len(all_students)} students.")

    # READ one student
    print("\nLooking up student by id...")
    student = get_student_by_id(conn, id1)

    # fetchone() can return None, so check before indexing the row.
    if student is not None:
        print(
            f"  Found: {student['name']}, "
            f"Grade {student['grade']}, "
            f"GPA {student['gpa']}"
        )
    else:
        print("  Student not found.")

    # UPDATE
    print("\nUpdating Alice's GPA to 4.0...")
    was_updated = update_student_gpa(conn, id1, 4.0)

    if was_updated:
        print("  Student GPA updated successfully.")
    else:
        print("  Student was not found.")

    print_roster(conn)

    # DELETE
    print("\nDeleting Bob...")
    was_deleted = delete_student(conn, id2)

    if was_deleted:
        print("  Student deleted successfully.")
    else:
        print("  Student was not found.")

    print_roster(conn)

    # Always close the connection when finished using it.
    conn.close()
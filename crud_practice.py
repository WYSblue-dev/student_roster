import sqlite3
# reading practical sql there is the line in the sql file that is
# SELECT version;
# I don't know if this standard library package call does the same thing but
# we'll see soon. I noticed when digging quickly to the _sqlite3.pyi that
# there is a mention to Blob imported as Blob? What is Blob? I've heard this
# referred to as storage before.
print(sqlite3.version)
connection = sqlite3.connect("bookstore.db")
cursor = connection.cursor()
# don't forget to PRAGMA foreigh_key = ON to have the foreign key to work
cursor.execute("PRAGMA foreign_key = ON")
cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    price REAL NOT NULL,
    in_stock INTEGER DEFAULT 1
               )
""")
# note the REAL in use here. I don't know exactly what that is for.
# Why do we default the in_stock to 1?

books = [
    ("Dune", "Frank Herbert", 15.99, 1),
    ("Neuromancer", "William Gibson", 12.99, 1),
    ("Snow Crash", "Neal Stephenson", 14.99, 1),
    ("The Left Hand of Darkness", "Ursula K. Le Guin", 13.99, 0),
    ("Kindred", "Octavia Butler", 11.99, 1),
]
# # This is the Create portion of the CRUD that adds instances to the table
# adds the multiple rows but be sure to use the placeholders to avoid injection
cursor.executemany("""
    INSERT OR IGNORE INTO books (title, author, price, in_stock)
    VALUES (?, ?, ?, ?)
""", books)
# inserts data into books table
# this is the makemigrations/changes to the connected database
connection.commit()

# This is the read portion of the CRUD
print("=== All Books ===")
cursor.execute("SELECT * FROM books")
for row in cursor.fetchall():
    # what is this called again? conditional statement assigned to the
    # name var status? This is specific to the value displayed for every iter
    status = "In Stock" if row[4] else "Out of Stock"
    # shows the indi values associated with the colums of the table.
    print(f"  [{row[0]}] {row[1]}] by {row[2]} - ${row[3]:.2f} ({status})")

# This is going to be another example of the create of CRUD
# but this time it will be an example of a indi row by itself
cursor.execute("""
    INSERT INTO books (title, author, price, in_stock) VALUES (?, ?, ?, ?)
""", ("Foundation", "Issac Asimov", 13.49, 1))
connection.commit()

# NOTE THAT WITH THE UPDATE AND DELETE THAT "WHERE id = x" where x is a int
# must be used. If not all rows will be updated.
# example of update of the CRUD
cursor.execute("UPDATE books SET price = 17.99 WHERE id = 1")
connection.commit()
# example of delete of the CRUD
cursor.execute("DELETE FROM books WHERE id = 3")
connection.commit()

# now a read statement to see the changes
cursor.execute("SELECT id, title FROM books")
for row in cursor.fetchall():
    print(f". [{row[0]}] {row[1]}")

# finally close out the connection to the database file.
connection.close()

# How can we stop the duplication of the rows in the database upon running the
# program? Must be a means to stop the dups

# Also there is the mention of the fetchone() call that will grab a tuple or
# None for the information regarding one singular row. Big conceptula diff is
# fetchall return a dictionary(all matching rows) for the row whereas fetchone
# (returns only the first row matching)is a tuple
import sqlite3

# Create (or open) the database file
conn = sqlite3.connect("database.db")

# Create a cursor object
cursor = conn.cursor()

# Create the users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

# Save the changes
conn.commit()

# Close the connection
conn.close()

print("Database and users table created successfully!")
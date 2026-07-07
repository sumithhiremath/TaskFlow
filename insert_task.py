import sqlite3

# Connect to the database
conn = sqlite3.connect("taskflow.db")

# Create a cursor
cursor = conn.cursor()

# Insert one task
cursor.execute("""
INSERT INTO tasks (title)
VALUES ('Learn Flask')
""")

# Save the changes
conn.commit()

# Close the connection
conn.close()

print("Task inserted successfully!")
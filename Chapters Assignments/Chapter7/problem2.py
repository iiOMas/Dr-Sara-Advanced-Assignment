import sqlite3

conn = sqlite3.connect('school.db')
cursor = conn.cursor()

name = "Hassan"
grade = 88.5

cursor.execute('INSERT INTO students (name, grade) VALUES (?, ?)', (name, grade))
conn.commit()

cursor.execute('SELECT * FROM students')
print("--- Updated Records ---")
for row in cursor.fetchall():
    print(row)

conn.close()
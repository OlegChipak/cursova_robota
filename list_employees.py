import sqlite3

conn = sqlite3.connect("farm.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM employees")
employees = cursor.fetchall()

for emp in employees:
    print(f"ID: {emp[0]}, Name: {emp[1]}")

conn.close()

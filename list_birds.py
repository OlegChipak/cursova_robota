import sqlite3

conn = sqlite3.connect("farm.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT birds.id, birds.species, birds.age, employees.name
    FROM birds
    LEFT JOIN employees ON birds.employee_id = employees.id
""")
birds = cursor.fetchall()

for bird in birds:
    print(f"ID: {bird[0]}, Вид: {bird[1]}, Вік: {bird[2]}, Відповідальний: {bird[3]}")

conn.close()

import sqlite3

# Підключення до бази
conn = sqlite3.connect("farm.db")
cursor = conn.cursor()

# Ввід даних про працівника
name = input("Введіть ім'я працівника: ")

# Додаємо працівника в таблицю
cursor.execute("INSERT INTO employees (name) VALUES (?)", (name,))

conn.commit()
conn.close()

print(f"Працівник '{name}' доданий у базу!")

import sqlite3

# Підключення до бази
conn = sqlite3.connect("farm.db")
cursor = conn.cursor()

# Спершу покажемо усіх працівників, щоб прив’язати птаха
cursor.execute("SELECT * FROM employees")
employees = cursor.fetchall()

print("Список працівників:")
for emp in employees:
    print(f"ID: {emp[0]}, Name: {emp[1]}")

# Ввід даних про птаха
species = input("Введіть вид птаха (наприклад, курка): ")
age = int(input("Введіть вік птаха (у місяцях): "))
employee_id = int(input("Введіть ID працівника, відповідального за птаха: "))

# Додаємо птаха в таблицю
cursor.execute(
    "INSERT INTO birds (species, age, employee_id) VALUES (?, ?, ?)",
    (species, age, employee_id)
)

conn.commit()
conn.close()

print(f"Птах '{species}' доданий у базу!")

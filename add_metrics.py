import sqlite3
from datetime import datetime

conn = sqlite3.connect("farm.db")
cursor = conn.cursor()

# Показуємо птахів
cursor.execute("SELECT * FROM birds")
birds = cursor.fetchall()
print("Список птахів:")
for bird in birds:
    print(f"ID: {bird[0]}, Вид: {bird[1]}, Вік: {bird[2]}")

# Ввід даних
bird_id = int(input("Введіть ID птаха: "))
weight_gain = float(input("Приріст маси (кг): "))
eggs = int(input("Кількість яєць: "))
date = datetime.now().strftime("%Y-%m-%d")

# Додаємо показники
cursor.execute(
    "INSERT INTO metrics (bird_id, weight_gain, eggs, date) VALUES (?, ?, ?, ?)",
    (bird_id, weight_gain, eggs, date)
)

conn.commit()
conn.close()

print(f"Показники для птаха ID {bird_id} додані!")

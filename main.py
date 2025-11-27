import sqlite3
from datetime import datetime

DB_NAME = "farm.db"

# =================== Працівники ===================
def add_employee():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    name = input("Введіть ім'я працівника: ")
    cursor.execute("INSERT INTO employees (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()
    print(f"Працівник '{name}' доданий!\n")

def list_employees():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()
    if not employees:
        print("Поки немає працівників.\n")
    else:
        print("Список працівників:")
        for emp in employees:
            print(f"ID: {emp[0]}, Name: {emp[1]}")
    print()
    conn.close()

# =================== Птахи ===================
def add_bird():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()
    if not employees:
        print("Спочатку додайте працівників!\n")
        conn.close()
        return
    print("Список працівників:")
    for emp in employees:
        print(f"ID: {emp[0]}, Name: {emp[1]}")
    species = input("Введіть вид птаха: ")
    age = int(input("Введіть вік птаха (місяці): "))
    employee_id = int(input("Введіть ID відповідального працівника: "))
    cursor.execute(
        "INSERT INTO birds (species, age, employee_id) VALUES (?, ?, ?)",
        (species, age, employee_id)
    )
    conn.commit()
    conn.close()
    print(f"Птах '{species}' доданий!\n")

def list_birds():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT b.id, b.species, b.age, e.name
        FROM birds b
        LEFT JOIN employees e ON b.employee_id = e.id
    """)
    birds = cursor.fetchall()
    if not birds:
        print("Поки немає птахів.\n")
    else:
        print("Список птахів:")
        for bird in birds:
            print(f"ID: {bird[0]}, Вид: {bird[1]}, Вік: {bird[2]}, Відповідальний: {bird[3]}")
    print()
    conn.close()

def edit_bird():
    list_birds()
    bird_id = int(input("Введіть ID птаха, якого редагувати: "))
    species = input("Новий вид птаха: ")
    age = int(input("Новий вік (місяці): "))
    employee_id = int(input("ID нового відповідального працівника: "))
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE birds
        SET species = ?, age = ?, employee_id = ?
        WHERE id = ?
    """, (species, age, employee_id, bird_id))
    conn.commit()
    conn.close()
    print("Птах оновлений!\n")

def delete_bird():
    list_birds()
    bird_id = int(input("Введіть ID птаха, якого видалити: "))
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM birds WHERE id = ?", (bird_id,))
    conn.commit()
    conn.close()
    print("Птах видалений!\n")

# =================== Показники продуктивності ===================
def add_metrics():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM birds")
    birds = cursor.fetchall()
    if not birds:
        print("Спочатку додайте птахів!\n")
        conn.close()
        return
    print("Список птахів:")
    for bird in birds:
        print(f"ID: {bird[0]}, Вид: {bird[1]}, Вік: {bird[2]}")
    bird_id = int(input("Введіть ID птаха: "))
    weight_gain = float(input("Приріст маси (кг): "))
    eggs = int(input("Кількість яєць: "))
    date = datetime.now().strftime("%Y-%m-%d")
    cursor.execute(
        "INSERT INTO metrics (bird_id, weight_gain, eggs, date) VALUES (?, ?, ?, ?)",
        (bird_id, weight_gain, eggs, date)
    )
    conn.commit()
    conn.close()
    print(f"Показники для птаха ID {bird_id} додані!\n")

def analytics():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(weight_gain), SUM(eggs) FROM metrics")
    total = cursor.fetchone()
    print(f"\nЗагальний приріст маси: {total[0] or 0} кг")
    print(f"Загальна кількість яєць: {total[1] or 0}\n")

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()
    for emp in employees:
        cursor.execute("""
            SELECT SUM(m.weight_gain), SUM(m.eggs)
            FROM metrics m
            JOIN birds b ON m.bird_id = b.id
            WHERE b.employee_id = ?
        """, (emp[0],))
        emp_total = cursor.fetchone()
        print(f"{emp[1]} — Приріст маси: {emp_total[0] or 0} кг, Яєць: {emp_total[1] or 0}")
    print()
    conn.close()

# =================== Меню ===================
def main_menu():
    while True:
        print("=== Автоматизована система обліку птахоферми ===")
        print("1. Додати працівника")
        print("2. Додати птаха")
        print("3. Додати показники продуктивності")
        print("4. Показати аналітику")
        print("5. Переглянути працівників")
        print("6. Переглянути птахів")
        print("7. Редагувати птаха")
        print("8. Видалити птаха")
        print("0. Вихід")
        choice = input("Виберіть опцію: ")
        if choice == "1":
            add_employee()
        elif choice == "2":
            add_bird()
        elif choice == "3":
            add_metrics()
        elif choice == "4":
            analytics()
        elif choice == "5":
            list_employees()
        elif choice == "6":
            list_birds()
        elif choice == "7":
            edit_bird()
        elif choice == "8":
            delete_bird()
        elif choice == "0":
            print("Вихід з програми...")
            break
        else:
            print("Невірний вибір, спробуйте ще раз.\n")

if __name__ == "__main__":
    main_menu()

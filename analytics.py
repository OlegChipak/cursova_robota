import sqlite3

conn = sqlite3.connect("farm.db")
cursor = conn.cursor()

# Загальні показники
cursor.execute("SELECT SUM(weight_gain), SUM(eggs) FROM metrics")
total = cursor.fetchone()
print(f"Загальний приріст маси: {total[0] or 0} кг")
print(f"Загальна кількість яєць: {total[1] or 0}")

# Показники по працівниках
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

conn.close()

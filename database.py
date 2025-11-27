import sqlite3

# Підключення до бази даних (створиться, якщо її немає)
connection = sqlite3.connect("farm.db")

cursor = connection.cursor()

# Таблиця працівників
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")

# Таблиця птахів
cursor.execute("""
CREATE TABLE IF NOT EXISTS birds (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    species TEXT NOT NULL,
    age INTEGER,
    employee_id INTEGER,
    FOREIGN KEY (employee_id) REFERENCES employees(id)
)
""")


# Таблиця показників продуктивності птахів
cursor.execute("""
CREATE TABLE IF NOT EXISTS metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bird_id INTEGER,
    weight_gain REAL,
    eggs INTEGER,
    date TEXT,
    FOREIGN KEY (bird_id) REFERENCES birds(id)
)
""")

connection.commit()
connection.close()

print("База даних створена з таблицями employees і birds!")

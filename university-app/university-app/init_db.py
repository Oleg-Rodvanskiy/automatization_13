import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Таблица занятий
cursor.execute('''
CREATE TABLE classes (
    id INTEGER PRIMARY KEY,
    subject TEXT,
    time TEXT,
    room TEXT
)
''')

# Таблица студентов
cursor.execute('''
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    login TEXT,
    password TEXT,
    absences INTEGER
)
''')

# Данные занятий
cursor.executemany('''
INSERT INTO classes VALUES (?, ?, ?, ?)
''', [
    (1, "Юриспруденция", "15:00", "АД420"),
    (2, "Философия", "09:00", "3450"),
    (3, "Высшая математика", "17:40", "Б407"),
    (4, "Физическая культура", "10:00", "Спортзал №2")
])

# Данные студентов
cursor.executemany('''
INSERT INTO students VALUES (?, ?, ?, ?)
''', [
    (1, "yvmelni", "oijB64", 0),
    (2, "azakhar", "KLJH1", 13),
    (3, "ashamrai", "juhYGd3", 4)
])

conn.commit()
conn.close()

print("База данных создана")

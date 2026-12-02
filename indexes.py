import sqlite3
import time

# Подключаемся к базе данных.
conn = sqlite3.connect("lab.db")
cursor = conn.cursor()

# Пересоздаём таблицу employees для чистоты эксперимента.
cursor.execute("DROP TABLE IF EXISTS employees")

cursor.execute("""
CREATE TABLE employees(
    id INTEGER PRIMARY KEY,
    department INTEGER
)
""")

# Формируем данные: 50000 записей.
# id от 1 до 50000, department = остаток от деления id на 100.
# Такой способ даёт примерно по 500 строк на каждое значение department.
data = [(i, i % 100) for i in range(1, 50001)]

# Массовая вставка всех записей одной транзакцией.
cursor.executemany("INSERT INTO employees VALUES (?, ?)", data)
conn.commit()

# Список для хранения времени выполнения запросов без индекса.
times_without_index = []

# Три измерения времени выполнения запроса без индекса.
for i in range(3):
    start = time.perf_counter()

    cursor.execute("""
    SELECT *
    FROM employees
    WHERE department = 50
    """)

    cursor.fetchall()

    end = time.perf_counter()
    times_without_index.append(end - start)

# Создаём индекс по столбцу department для ускорения поиска.
cursor.execute("""
CREATE INDEX idx_department 
ON employees (department)
""")
conn.commit()

# Список для хранения времени выполнения запросов с индексом.
times_with_index = []

# Три измерения времени выполнения того же запроса, но уже при наличии индекса.
for i in range(3):
    start = time.perf_counter()

    cursor.execute("""
    SELECT *
    FROM employees
    WHERE department = 50
    """)
    cursor.fetchall()

    end = time.perf_counter()
    times_with_index.append(end - start)

# Вывод результатов измерений и средних значений.
print("Без индекса:", times_without_index)
print("С индексом:", times_with_index)

avg_without = sum(times_without_index) / len(times_without_index)
avg_with = sum(times_with_index) / len(times_with_index)
print("Средние значения:", avg_without, avg_with)

# Закрываем соединение с базой данных.
conn.close()

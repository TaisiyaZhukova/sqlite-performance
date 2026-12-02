import sqlite3
import time

# Списки для хранения результатов измерений по каждому варианту.
times_no_transaction = []   # Время вставки с коммитом после каждой строки.
times_single_transaction = []  # Время вставки в одной транзакции.

# Эксперимент 1: вставка с коммитом после каждой строки (без общей транзакции)
for i in range(3):
    # Открываем новое соединение с базой данных.
    conn = sqlite3.connect("lab.db")
    cursor = conn.cursor()

    # Пересоздаём таблицу users перед каждым измерением, чтобы обеспечить
    # одинаковые начальные условия.
    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.execute("""
    CREATE TABLE users(
        id INTEGER PRIMARY KEY,
        name TEXT
    )
    """)

    # Формируем 15000 записей вида (1, "name_1") ... (15000, "name_15000").
    data = [(i, f"name_{i}") for i in range(1, 15001)]

    # Фиксируем момент начала вставки.
    start = time.perf_counter()

    # Вставляем записи по одной, выполняя commit() после каждой.
    for row in data:
        cursor.execute("INSERT INTO users VALUES (?, ?)", row)
        conn.commit()

    # Конец измеряемого интервала.
    end = time.perf_counter()

    # Сохраняем длительность текущего измерения.
    times_no_transaction.append(end - start)

    # Закрываем соединение.
    conn.close()

# Эксперимент 2: вставка всех записей в рамках одной транзакции
for i in range(3):
    conn = sqlite3.connect("lab.db")
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.execute("""
    CREATE TABLE users(
        id INTEGER PRIMARY KEY,
        name TEXT
    )
    """)

    data = [(i, f"name_{i}") for i in range(1, 15001)]

    start = time.perf_counter()

    # Массовая вставка всех записей одним вызовом executemany().
    # Фиксация выполняется единожды после вставки всех строк.
    cursor.executemany("INSERT INTO users VALUES (?, ?)", data)
    conn.commit()

    end = time.perf_counter()

    times_single_transaction.append(end - start)

    conn.close()

# Вывод результатов
print("Без транзакции:", times_no_transaction)
print("С транзакцией:", times_single_transaction)

# Вычисляем и выводим среднее арифметическое трёх измерений.
print("Среднее без транзакции:",
      sum(times_no_transaction) / len(times_no_transaction))
print("Среднее с транзакцией:",
      sum(times_single_transaction) / len(times_single_transaction))

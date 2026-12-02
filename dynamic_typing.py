import sqlite3

# Подключаемся к базе данных (файл lab.db будет создан, если его нет).
conn = sqlite3.connect('lab.db')
# Создаём курсор для выполнения SQL-запросов.
cursor = conn.cursor()

# Удаляем таблицу products, если она уже существует, чтобы начать с чистого листа.
cursor.execute("DROP TABLE IF EXISTS products")

# Создаём таблицу products с явно указанными типами столбцов.
#  - id    : INTEGER PRIMARY KEY
#  - quantity : INTEGER
#  - price    : REAL
#  - code     : TEXT
cursor.execute("""
CREATE TABLE products(
    id INTEGER PRIMARY KEY,
    quantity INTEGER,
    price REAL,
    code TEXT
)
""")

# Формируем тестовый набор из пяти записей, иллюстрирующий гибкость типов.
# Записи специально содержат значения, типы которых не всегда совпадают
# с объявленными типами столбцов.
data = [
    # 1. Запись с целыми значениями, соответствующими схеме.
    (1, 10, 100.5, "A001"),
    # 2. Числовые значения, переданные как строки.
    (2, "20", "200.75", "A002"),
    # 3. Вещественное число в INTEGER-столбце, целое число в TEXT-столбце.
    (3, 15.8, 300.1, 12345),
    # 4. Текстовые значения, не являющиеся числами, в том числе кириллица.
    (4, "text", "abc", "код"),
    # 5. Все значения равны NULL.
    (5, None, None, None)
]

# Массовая вставка всех пяти записей одной командой.
cursor.executemany(
    "INSERT INTO products VALUES (?, ?, ?, ?)",
    data
)

# Фиксируем изменения в базе данных.
conn.commit()

# Выполняем запрос, который для каждой строки возвращает значения столбцов
# и их фактический тип, определённый функцией typeof().
cursor.execute("""
SELECT
id,
quantity,
typeof(quantity),
price,
typeof(price),
code,
typeof(code)
FROM products
""")

# Извлекаем все строки результата.
rows = cursor.fetchall()

# Выводим каждую строку в консоль для анализа.
for row in rows:
    print(row)

# Закрываем соединение с базой данных.
conn.close()

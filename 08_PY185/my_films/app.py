import psycopg2
from psycopg2 import extras

connection = psycopg2.connect(dbname="films")

try:
    with connection:
        with connection.cursor(cursor_factory=extras.DictCursor) as cursor:
            cursor.execute("SELECT * FROM directors")
            rows = cursor.fetchall()
finally:
    connection.close()

for row in rows:
    print(row["name"])

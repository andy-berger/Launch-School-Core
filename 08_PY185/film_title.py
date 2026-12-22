import psycopg2
from psycopg2 import extras

connection = psycopg2.connect(dbname="films")

try:
    with connection:
        with connection.cursor(cursor_factory=extras.DictCursor) as cursor:
            cursor.execute("""
                SELECT * FROM films
                JOIN directors
                ON films.director_id = directors.id
                WHERE name = 'Sidney Lumet'
            """)

            film = cursor.fetchone()

finally:
    connection.close()

print(film["title"])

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
                WHERE directors.name = 'Francis Ford Coppola'
                ORDER BY duration DESC;
            """)

            films = cursor.fetchall()

finally:
    connection.close()

print(films[1]["duration"])

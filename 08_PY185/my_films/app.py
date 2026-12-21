import psycopg2

connection = psycopg2.connect(dbname="films")

cursor = connection.cursor()
cursor.execute("SELECT * FROM directors")

rows = cursor.fetchall()

cursor.close()
connection.close()

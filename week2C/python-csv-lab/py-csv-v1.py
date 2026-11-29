import psycopg2 # pyright: ignore[reportMissingModuleSource]


conn = psycopg2.connect(
    dbname="postgres",
    user="ubuntu",       # Replace with your PostgreSQL username
    password="2061",   # Replace with your PostgreSQL password
    host="localhost"
)
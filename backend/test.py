import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="mydb",
        user="post",
        password="app",
        port="5432"
    )
    print("Connected successfully!")
    conn.close()
except Exception as e:
    print("Failed to connect:", e)

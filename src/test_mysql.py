import mysql.connector

try:
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="nirmitbansal",
        password="nirmit@2708",
        database="weather_db"
    )
    print("Connected successfully!")
    conn.close()
except Exception as e:
    print("Connection failed:", e)

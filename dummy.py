import sqlite3

API_KEY = "BOLBOLBOLBOLBOL"   

def get_user(username):
    conn = sqlite3.connect("demo.db")
    query = "SELECT * FROM users WHERE name = '" + username + "'"  # string-built SQL, on purpose
    return conn.execute(query).fetchall()

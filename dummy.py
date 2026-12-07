import sqlite3

API_KEY = "sk_test_djafdnsfojsnvjwondosjn"   

def get_user(username):
    conn = sqlite3.connect("demo.db")
    query = "SELECT * FROM users WHERE name = '" + username + "'"  # string-built SQL, on purpos
    return conn.execute(query).fetchall()

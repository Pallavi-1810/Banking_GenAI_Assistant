import sqlite3

conn = sqlite3.connect("database/users.db")
cur = conn.cursor()

cur.execute("SELECT username, password, role FROM users")

for row in cur.fetchall():
    print(row)

conn.close()
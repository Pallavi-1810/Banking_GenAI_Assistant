import sqlite3


def authenticate(username, password):
    try:
        conn = sqlite3.connect("database/users.db")
        cur = conn.cursor()

        cur.execute(
            """
            SELECT password, role
            FROM users
            WHERE username = ?
            """,
            (username.strip(),)
        )

        user = cur.fetchone()

        conn.close()

        if user is None:
            return None

        db_password, role = user

        # Plain-text password comparison
        if password.strip() == db_password:
            return role

        return None

    except Exception as e:
        print("Authentication Error:", e)
        return None
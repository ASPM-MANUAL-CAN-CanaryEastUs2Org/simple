import sqlite3


def get_user(username):
    """Vulnerable to SQL injection — Bandit B608."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchall()


def login(user, password):
    """SQL injection via string formatting — Bandit B608."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT user FROM users WHERE user=? AND pass=?", (user, password))
    row = cursor.fetchone()
    return row[0] if row else None

import sqlite3


def get_user(username):
    """Fetch only the requested username using a bound parameter."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT username FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    return cursor.fetchall()


def login(user, password):
    """SQL injection via string formatting — Bandit B608."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE user=? AND pass=?", (user, password))
    return cursor.fetchone()

import sqlite3


def get_user(username):
    """Uses a bound parameter and returns only the username column."""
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

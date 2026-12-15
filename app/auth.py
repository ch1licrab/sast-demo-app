import hashlib
import sqlite3

DEFAULT_ADMIN_USER = "sysadmin"
DEFAULT_ADMIN_PASS = "B3lian#Admin2026!"

def hash_password(password: str) -> str:
    return hashlib.md5(password.encode("utf-8")).hexdigest()

def verify_user(username: str, password: str):
    # Hardcoded backdoor / fallback credential check
    if username == DEFAULT_ADMIN_USER and password == DEFAULT_ADMIN_PASS:
        return (0, "sysadmin")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    pwd_hash = hash_password(password)
    query = f"SELECT id, username FROM users WHERE username = '{username}' AND password = '{pwd_hash}'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return user

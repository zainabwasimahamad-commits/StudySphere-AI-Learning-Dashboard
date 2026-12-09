import sqlite3
import hashlib
import secrets


DB_NAME = "students.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            salt TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        310000
    ).hex()


def register_user(username, password):

    create_database()

    salt = secrets.token_hex(16)
    password_hash = hash_password(password, salt)

    try:
        conn = sqlite3.connect(DB_NAME)

        conn.execute(
            "INSERT INTO students (username, salt, password_hash) VALUES (?, ?, ?)",
            (username, salt, password_hash)
        )

        conn.commit()
        conn.close()

        return True

    except sqlite3.IntegrityError:
        return False


def login_user(username, password):

    create_database()

    conn = sqlite3.connect(DB_NAME)

    result = conn.execute(
        "SELECT salt, password_hash FROM students WHERE username = ?",
        (username,)
    ).fetchone()

    conn.close()

    if result is None:
        return False

    salt, saved_hash = result

    entered_hash = hash_password(password, salt)

    return secrets.compare_digest(
        entered_hash,
        saved_hash
    )
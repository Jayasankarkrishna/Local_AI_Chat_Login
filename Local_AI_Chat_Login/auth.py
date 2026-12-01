"""Local account storage for the single-machine learning application."""
import hashlib
import hmac
import re
import secrets
import sqlite3
from pathlib import Path

DATABASE = Path(__file__).with_name("accounts.sqlite3")


def connect():
    connection = sqlite3.connect(DATABASE, timeout=10)
    connection.execute(
        "CREATE TABLE IF NOT EXISTS users "
        "(username TEXT PRIMARY KEY, salt BLOB NOT NULL, digest BLOB NOT NULL)"
    )
    return connection


def password_digest(password, salt):
    return hashlib.scrypt(
        password.encode("utf-8"), salt=salt, n=16384, r=8, p=1, dklen=32
    )


def register(username, password):
    username = username.strip().lower()
    if not re.fullmatch(r"[a-z0-9_]{3,32}", username):
        raise ValueError("Use 3–32 letters, numbers, or underscores for your username.")
    if not 8 <= len(password) <= 128:
        raise ValueError("Use a password between 8 and 128 characters.")
    salt = secrets.token_bytes(16)
    digest = password_digest(password, salt)
    try:
        with connect() as connection:
            connection.execute(
                "INSERT INTO users VALUES (?, ?, ?)", (username, salt, digest)
            )
    except sqlite3.IntegrityError as error:
        raise ValueError("That username is already registered.") from error
    return username


def authenticate(username, password):
    username = username.strip().lower()
    if len(password) > 128:
        return None
    with connect() as connection:
        row = connection.execute(
            "SELECT salt, digest FROM users WHERE username = ?", (username,)
        ).fetchone()
    salt, expected = row if row else (b"local-dummy-salt", b"\x00" * 32)
    actual = password_digest(password, salt)
    return username if hmac.compare_digest(actual, expected) and row else None
